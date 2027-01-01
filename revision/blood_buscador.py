#!/usr/bin/env python3
"""Blood Clear — Fase 4 (Parte 1): Buscador determinista sobre código Blood.

Responde preguntas directas en castellano o filtros por CLI sin LLM:
- «¿qué toca la red?»
- «¿qué escribe en disco?»
- «¿qué es rojo?» / «¿qué es ámbar?» / «¿qué es verde?»
- «¿qué es inseguro?»
- «¿quién llama a <funcion>?»

Si ninguna función cumple, imprime exactamente `ninguna`.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from compositor.blood_compositor import (  # noqa: E402
    ETIQUETA_RIESGO,
    cargar_diccionario,
    componer_fichero,
    _buscar_entrada,
    _normalizar_id,
)


def _efectos_canonicos_funcion(
    fn: dict[str, Any],
    nucleo: dict[str, dict[str, Any]],
    libreria: dict[str, dict[str, Any]],
) -> set[str]:
    """Devuelve las etiquetas de efecto canónicas (red, disco-escritura, reloj, etc.) de una función."""
    tags: set[str] = set()
    for ef in fn.get("efectos", []):
        clase = ef.get("clase", "")
        nombre = _normalizar_id(ef.get("nombre", ""))
        if clase == "extern_service":
            tags.update(nucleo.get("core.extern_service", {}).get("efectos", []))
            continue
        entry = _buscar_entrada(nombre, nucleo, libreria)
        if entry is not None:
            tags.update(entry.get("efectos", []))
    for call in fn.get("llamadas", []):
        entry = _buscar_entrada(call["nombre"], nucleo, libreria)
        if entry is not None:
            tags.update(entry.get("efectos", []))
    return tags


def interpretar_pregunta(pregunta: str) -> dict[str, str | None]:
    """Traduce deterministamente una pregunta en castellano a filtro estructurado."""
    q = pregunta.strip().lower()
    # «¿quién llama a X?»
    m = re.search(r"llama\s+a\s+([a-zA-Z0-9_.-]+)", q)
    if m:
        return {"efecto": None, "riesgo": None, "llama_a": m.group(1)}

    # Riesgo por color
    if re.search(r"\brojo\b|\brojas\b|\brojos\b", q):
        return {"efecto": None, "riesgo": "rojo", "llama_a": None}
    if re.search(r"\b[aá]mbar\b", q):
        return {"efecto": None, "riesgo": "ambar", "llama_a": None}
    if re.search(r"\bverde\b|\bverdes\b", q):
        return {"efecto": None, "riesgo": "verde", "llama_a": None}

    # Efectos
    if re.search(r"\bred\b|\bhttp\b|\bsocket\b|\bdns\b|\btls\b", q):
        return {"efecto": "red", "riesgo": None, "llama_a": None}
    if re.search(r"escribe.*disco|disco.*escritura|escritura", q):
        return {"efecto": "disco-escritura", "riesgo": None, "llama_a": None}
    if re.search(r"lee.*disco|disco.*lectura|certificados", q):
        return {"efecto": "disco-lectura", "riesgo": None, "llama_a": None}
    if re.search(r"\bborra|\bborrado\b|\belimina", q):
        return {"efecto": "borrado", "riesgo": None, "llama_a": None}
    if re.search(r"\breloj\b|\btiempo\b|\bclock\b", q):
        return {"efecto": "reloj", "riesgo": None, "llama_a": None}
    if re.search(r"\bproceso|\bprocesos\b", q):
        return {"efecto": "procesos", "riesgo": None, "llama_a": None}
    if re.search(r"\binsegur|\bunsafe\b", q):
        return {"efecto": "inseguro", "riesgo": None, "llama_a": None}
    if re.search(r"\bffi\b|\bc\b", q):
        return {"efecto": "ffi", "riesgo": None, "llama_a": None}
    if re.search(r"\bconsola\b|\bstdio\b", q):
        return {"efecto": "consola", "riesgo": None, "llama_a": None}
    if re.search(r"\bconcurren|\btarea|\bhilo", q):
        return {"efecto": "concurrencia", "riesgo": None, "llama_a": None}

    return {"efecto": None, "riesgo": None, "llama_a": None}


def buscar_en_composicion(
    comp: dict[str, Any],
    *,
    efecto: str | None = None,
    riesgo: str | None = None,
    llama_a: str | None = None,
) -> list[dict[str, Any]]:
    nucleo, libreria = cargar_diccionario()
    resultados: list[dict[str, Any]] = []
    for fn in comp.get("funciones", []):
        tags = _efectos_canonicos_funcion(fn, nucleo, libreria)
        if efecto and efecto not in tags:
            continue
        if riesgo and fn["riesgo"] != riesgo:
            continue
        if llama_a:
            callees = {c["nombre"] for c in fn.get("llamadas", [])}
            if llama_a not in callees:
                continue
        resultados.append(
            {
                "nombre": fn["nombre"],
                "namespace": fn.get("namespace"),
                "linea_inicio": fn["linea_inicio"],
                "linea_fin": fn["linea_fin"],
                "riesgo": fn["riesgo"],
                "efectos_tags": sorted(tags),
                "resumen": fn["resumen_corto"],
            }
        )
    return resultados


def formatear_busqueda(resultados: list[dict[str, Any]]) -> str:
    if not resultados:
        return "ninguna\n"
    lineas: list[str] = []
    for r in resultados:
        tags = f" [{', '.join(r['efectos_tags'])}]" if r["efectos_tags"] else ""
        lineas.append(
            f"- {ETIQUETA_RIESGO[r['riesgo']]} `{r['nombre']}` "
            f"(L{r['linea_inicio']}–L{r['linea_fin']}){tags} — {r['resumen']}"
        )
    return "\n".join(lineas) + "\n"


def buscar_fichero(
    path: Path,
    *,
    pregunta: str | None = None,
    efecto: str | None = None,
    riesgo: str | None = None,
    llama_a: str | None = None,
) -> tuple[list[dict[str, Any]], str]:
    if pregunta:
        parsed = interpretar_pregunta(pregunta)
        efecto = efecto or parsed["efecto"]
        riesgo = riesgo or parsed["riesgo"]
        llama_a = llama_a or parsed["llama_a"]
    _, _, comp = componer_fichero(path)
    res = buscar_en_composicion(comp, efecto=efecto, riesgo=riesgo, llama_a=llama_a)
    return res, formatear_busqueda(res)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Blood Clear — Buscador determinista en castellano (Fase 4)"
    )
    ap.add_argument("fichero", type=Path, help="Fichero .blood a consultar")
    ap.add_argument("--pregunta", "-q", type=str, default=None, help="Pregunta en castellano (p.ej. '¿qué toca la red?')")
    ap.add_argument("--efecto", type=str, default=None, help="Filtrar por efecto (red, disco-escritura, reloj, etc.)")
    ap.add_argument("--riesgo", choices=("verde", "ambar", "rojo"), default=None, help="Filtrar por semáforo")
    ap.add_argument("--llama-a", dest="llama_a", type=str, default=None, help="Funciones que llaman a este nombre")
    args = ap.parse_args(argv)

    _, texto = buscar_fichero(
        args.fichero,
        pregunta=args.pregunta,
        efecto=args.efecto,
        riesgo=args.riesgo,
        llama_a=args.llama_a,
    )
    print(texto, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
