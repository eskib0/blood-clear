#!/usr/bin/env python3
"""Blood Clear — Fase 1: Lector determinista de código Blood.

Desmonta ficheros `.blood` usando la gramática oficial tree-sitter de
`anomalyco/blood` (fijada en `blood-lock.json`), sin regex estructural y
sin interpretar ni inventar nada. Todo lo no reconocido o con error de
parseo se reporta explícitamente en `desconocidos` con su línea.
"""

from __future__ import annotations

import argparse
import ctypes
import json
import sys
from pathlib import Path
from typing import Any

import tree_sitter

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SO = REPO_ROOT / "gramatica" / "libtree-sitter-blood.so"
DEFAULT_LOCK = REPO_ROOT / "blood-lock.json"

KNOWN_TOP_LEVEL = frozenset(
    {
        "namespace_item",
        "manifest_item",
        "service_item",
        "layer_item",
        "fn_item",
        "struct_item",
        "enum_item",
        "const_item",
        "type_item",
        "use_item",
        "test_item",
        "doc_comment",
        "line_comment",
        "block_comment",
    }
)


def cargar_lenguaje(so_path: Path = DEFAULT_SO) -> tree_sitter.Language:
    if not so_path.exists():
        raise FileNotFoundError(
            f"No existe {so_path}. Ejecuta primero: bash lector/build_grammar.sh"
        )
    lib = ctypes.CDLL(str(so_path))
    fn = lib.tree_sitter_blood
    fn.restype = ctypes.c_void_p
    py_capsule_new = ctypes.pythonapi.PyCapsule_New
    py_capsule_new.restype = ctypes.py_object
    py_capsule_new.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_void_p]
    capsule = py_capsule_new(fn(), b"tree_sitter.Language", None)
    return tree_sitter.Language(capsule)


def leer_blood_commit(lock_path: Path = DEFAULT_LOCK) -> str:
    if not lock_path.exists():
        return "desconocido"
    data = json.loads(lock_path.read_text(encoding="utf-8"))
    return str(data.get("blood_commit_sha", "desconocido"))


def _texto(src: bytes, node: tree_sitter.Node) -> str:
    return src[node.start_byte : node.end_byte].decode("utf-8", errors="replace").strip()


def _linea(node: tree_sitter.Node) -> int:
    return node.start_point[0] + 1


def _extraer_brace_list(src: bytes, clause_node: tree_sitter.Node) -> list[str]:
    """Extrae elementos separados por coma dentro de un `brace_list`."""
    brace = None
    for ch in clause_node.named_children:
        if ch.type == "brace_list":
            brace = ch
            break
    if brace is None:
        return []

    items: list[str] = []
    actual: list[str] = []
    for ch in brace.children:
        if ch.type in ("{", "}"):
            continue
        if ch.type == ",":
            if actual:
                items.append("".join(actual).strip())
                actual = []
            continue
        actual.append(_texto(src, ch))
    if actual:
        items.append("".join(actual).strip())
    return [item for item in items if item]


def _extraer_parametros(src: bytes, fn_node: tree_sitter.Node) -> list[dict[str, Any]]:
    params_node = fn_node.child_by_field_name("parameters")
    if params_node is None:
        return []
    resultado: list[dict[str, Any]] = []
    for ch in params_node.named_children:
        if ch.type != "parameter":
            continue
        nombre_node = ch.child_by_field_name("name")
        tipo_node = ch.child_by_field_name("type")
        es_mut = any(tok.type == "mut" for tok in ch.children)
        resultado.append(
            {
                "nombre": _texto(src, nombre_node) if nombre_node else "",
                "tipo": _texto(src, tipo_node) if tipo_node else "",
                "mut": es_mut,
            }
        )
    return resultado


def _extraer_visibilidad(src: bytes, node: tree_sitter.Node) -> str | None:
    for ch in node.named_children:
        if ch.type == "visibility":
            return _texto(src, ch)
    return None


def _extraer_callee(src: bytes, call_node: tree_sitter.Node) -> str | None:
    """Devuelve el nombre de la función llamada, o None si es un constructor implícito `.Variant(...)`."""
    fn_child = call_node.child_by_field_name("function")
    if fn_child is None:
        return None
    # Si es `call_block_expr`, su hijo `function` suele ser ya un `call_expr` o `generic_call_expr`.
    if call_node.type == "call_block_expr" and fn_child.type in ("call_expr", "generic_call_expr"):
        return _extraer_callee(src, fn_child)
    # Ignorar variantes implícitas tipo `.Some(x)` o `.Err(e)`
    if fn_child.type == "primary" and fn_child.named_child_count == 1:
        if fn_child.named_children[0].type == "implicit_variant":
            return None
    return _texto(src, fn_child)


def _analizar_cuerpo(
    src: bytes, body_node: tree_sitter.Node | None
) -> tuple[list[str], list[str], list[dict[str, Any]]]:
    """Recorre el cuerpo de una función y extrae:
    - llama_a (únicos en orden estable de aparición)
    - provides (servicios provistos vía `provide { ... }`)
    - desconocidos (nodos ERROR o MISSING)
    """
    if body_node is None:
        return [], [], []

    llamadas: list[str] = []
    llamadas_vistas: set[str] = set()
    provides: list[str] = []
    provides_vistos: set[str] = set()
    desconocidos: list[dict[str, Any]] = []

    def registrar_llamada(nombre: str | None) -> None:
        if nombre and nombre not in llamadas_vistas:
            llamadas_vistas.add(nombre)
            llamadas.append(nombre)

    def registrar_provide(servicio: str) -> None:
        if servicio and servicio not in provides_vistos:
            provides_vistos.add(servicio)
            provides.append(servicio)

    def walk(node: tree_sitter.Node) -> None:
        if node.type == "ERROR" or node.is_missing:
            desconocidos.append(
                {
                    "tipo": "MISSING" if node.is_missing else "ERROR",
                    "linea": _linea(node),
                    "fragmento": _texto(src, node)[:120],
                }
            )
            return

        if node.type == "provide_expr":
            body_child = node.child_by_field_name("body")
            for ch in node.named_children:
                if body_child is not None and ch.id == body_child.id:
                    continue
                registrar_provide(_texto(src, ch))

        if node.type in ("call_expr", "generic_call_expr", "call_block_expr"):
            registrar_llamada(_extraer_callee(src, node))
            # Evitar doble recorrido de la función envuelta en call_block_expr, pero sí recorrer argumentos/bloque
            if node.type == "call_block_expr":
                fn_child = node.child_by_field_name("function")
                for ch in node.children:
                    if fn_child is not None and ch.id == fn_child.id:
                        # Recorrer solo los argumentos dentro de la llamada interna, no re-registrarla
                        for sub in fn_child.named_children:
                            if sub.type == "argument":
                                walk(sub)
                    else:
                        walk(ch)
                return

        for ch in node.children:
            walk(ch)

    walk(body_node)
    return llamadas, provides, desconocidos


def _extraer_funcion(
    src: bytes,
    fn_node: tree_sitter.Node,
    namespace: str | None,
    servicio_contenedor: str | None = None,
) -> dict[str, Any]:
    nombre_node = fn_node.child_by_field_name("name")
    ret_node = fn_node.child_by_field_name("return")
    body_node = fn_node.child_by_field_name("body")

    efectos: list[dict[str, str]] = []
    if servicio_contenedor:
        efectos.append({"clase": "extern_service", "nombre": servicio_contenedor})

    for ch in fn_node.named_children:
        if ch.type == "needs_clause":
            for item in _extraer_brace_list(src, ch):
                efectos.append({"clase": "needs", "nombre": item})
        elif ch.type == "fails_clause":
            for item in _extraer_brace_list(src, ch):
                efectos.append({"clase": "fails", "nombre": item})

    llamadas, provides, desconocidos = _analizar_cuerpo(src, body_node)
    for item in provides:
        efectos.append({"clase": "provides", "nombre": item})

    return {
        "nombre": _texto(src, nombre_node) if nombre_node else "",
        "namespace": namespace,
        "visibilidad": _extraer_visibilidad(src, fn_node),
        "linea_inicio": fn_node.start_point[0] + 1,
        "linea_fin": fn_node.end_point[0] + 1,
        "parametros": _extraer_parametros(src, fn_node),
        "devuelve": _texto(src, ret_node) if ret_node else None,
        "efectos": efectos,
        "llama_a": llamadas,
        "desconocidos": desconocidos,
    }


def _extraer_servicio(
    src: bytes, svc_node: tree_sitter.Node, namespace: str | None
) -> dict[str, Any]:
    nombre_node = svc_node.child_by_field_name("name")
    nombre = _texto(src, nombre_node) if nombre_node else ""
    es_extern = any(tok.type == "extern" for tok in svc_node.children)
    metodos = [
        _extraer_funcion(
            src,
            ch,
            namespace=f"{namespace}.{nombre}" if namespace else nombre,
            servicio_contenedor=nombre if es_extern else None,
        )
        for ch in svc_node.named_children
        if ch.type == "fn_item"
    ]
    return {
        "nombre": nombre,
        "extern": es_extern,
        "visibilidad": _extraer_visibilidad(src, svc_node),
        "linea_inicio": svc_node.start_point[0] + 1,
        "linea_fin": svc_node.end_point[0] + 1,
        "metodos": metodos,
    }


def _extraer_layer(
    src: bytes, layer_node: tree_sitter.Node, namespace: str | None
) -> list[dict[str, Any]]:
    nombres = [_texto(src, ch) for ch in layer_node.children_by_field_name("name")]
    layer_nombre = ".".join(nombres)
    svc_node = layer_node.child_by_field_name("service")
    svc_nombre = _texto(src, svc_node) if svc_node else None
    ns_layer = f"{namespace}.{layer_nombre}" if namespace else layer_nombre

    funciones: list[dict[str, Any]] = []
    for ch in layer_node.named_children:
        if ch.type == "fn_item":
            fn_info = _extraer_funcion(src, ch, namespace=ns_layer)
            if svc_nombre:
                fn_info["efectos"].insert(
                    0, {"clase": "layer_service", "nombre": svc_nombre}
                )
            funciones.append(fn_info)
    return funciones


def leer_fichero(
    path: Path,
    parser: tree_sitter.Parser,
    blood_commit: str,
    rel_base: Path = REPO_ROOT,
) -> dict[str, Any]:
    src = path.read_bytes()
    tree = parser.parse(src)
    root = tree.root_node

    try:
        fichero_label = str(path.resolve().relative_to(rel_base.resolve()))
    except ValueError:
        fichero_label = str(path)

    namespace: str | None = None
    servicios_externos: list[dict[str, Any]] = []
    funciones: list[dict[str, Any]] = []
    desconocidos: list[dict[str, Any]] = []

    for ch in root.named_children:
        if ch.type == "namespace_item":
            ident = next((c for c in ch.named_children if c.type == "identifier"), None)
            namespace = _texto(src, ident) if ident else _texto(src, ch)
        elif ch.type == "service_item":
            servicios_externos.append(_extraer_servicio(src, ch, namespace))
        elif ch.type == "layer_item":
            funciones.extend(_extraer_layer(src, ch, namespace))
        elif ch.type == "fn_item":
            funciones.append(_extraer_funcion(src, ch, namespace))
        elif ch.type == "ERROR" or ch.is_missing or ch.type not in KNOWN_TOP_LEVEL:
            desconocidos.append(
                {
                    "tipo": "MISSING" if ch.is_missing else ch.type,
                    "linea": _linea(ch),
                    "fragmento": _texto(src, ch)[:120],
                }
            )
        else:
            # Comprobar si algún nodo conocido (p.ej. struct_item, test_item) contiene ERROR interno
            def buscar_errores(n: tree_sitter.Node) -> None:
                if n.type == "ERROR" or n.is_missing:
                    desconocidos.append(
                        {
                            "tipo": "MISSING" if n.is_missing else "ERROR",
                            "linea": _linea(n),
                            "fragmento": _texto(src, n)[:120],
                        }
                    )
                    return
                for sub in n.children:
                    buscar_errores(sub)

            if ch.has_error:
                buscar_errores(ch)

    return {
        "fichero": fichero_label,
        "blood_commit": blood_commit,
        "namespace": namespace,
        "servicios_externos": servicios_externos,
        "funciones": funciones,
        "desconocidos": desconocidos,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Blood Clear — Lector determinista de ficheros .blood (Fase 1)"
    )
    ap.add_argument("ficheros", nargs="+", type=Path, help="Fichero(s) .blood a leer")
    ap.add_argument(
        "--so",
        type=Path,
        default=DEFAULT_SO,
        help="Ruta a libtree-sitter-blood.so",
    )
    ap.add_argument(
        "--lock",
        type=Path,
        default=DEFAULT_LOCK,
        help="Ruta a blood-lock.json",
    )
    args = ap.parse_args(argv)

    lang = cargar_lenguaje(args.so)
    parser = tree_sitter.Parser(lang)
    blood_commit = leer_blood_commit(args.lock)

    resultados = [leer_fichero(p, parser, blood_commit) for p in args.ficheros]
    salida: Any = resultados[0] if len(resultados) == 1 else resultados
    print(json.dumps(salida, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
