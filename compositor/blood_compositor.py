#!/usr/bin/env python3
"""Blood Clear — Fase 3: Compositor determinista (Markdown y HTML).

Combina la salida JSON del Lector (Fase 1) + `diccionario/nucleo.yaml` y
`diccionario/libreria.yaml` (Fase 2) para generar la explicación en castellano
con semáforo de riesgo (verde / ámbar / rojo), 100% determinista byte a byte
y sin ningún LLM. Toda frase explicativa sale del diccionario; lo que no está
se marca explícitamente como «sin traducir».
"""

from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from lector.blood_lector import cargar_lenguaje, leer_blood_commit, leer_fichero  # noqa: E402
import tree_sitter  # noqa: E402

NUCLEO_PATH = REPO_ROOT / "diccionario" / "nucleo.yaml"
LIBRERIA_PATH = REPO_ROOT / "diccionario" / "libreria.yaml"

ORDEN_RIESGO = {"verde": 0, "ambar": 1, "rojo": 2}
ETIQUETA_RIESGO = {
    "verde": "🟢 VERDE",
    "ambar": "🟡 ÁMBAR",
    "rojo": "🔴 ROJO",
}

# Mapeo determinista de tokens/patrones sintácticos a IDs de `diccionario/nucleo.yaml`
REGLAS_NUCLEO_LINEA: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\bextern\s+service\b"), "core.extern_service"),
    (re.compile(r"\bprovide\s*\{"), "core.provide"),
    (re.compile(r"\bneeds\s*\{"), "core.needs"),
    (re.compile(r"\bfails\s*\{"), "core.fails"),
    (re.compile(r"\blayer\s+"), "core.layer"),
    (re.compile(r"\bnamespace\s+"), "core.namespace"),
    (re.compile(r"\bPackage\s*\{"), "core.package"),
    (re.compile(r"@indirect\b"), "core.attr_indirect"),
    (re.compile(r"@export\b"), "core.attr_export"),
    (re.compile(r"@repr\s*\(\s*C\s*\)"), "core.attr_repr_c"),
    (re.compile(r"@derive\b"), "core.attr_derive"),
    (re.compile(r"\bscope\s*\{"), "core.scope_fork"),
    (re.compile(r"\bfork\s*\{"), "core.scope_fork"),
    (re.compile(r"\btry\s*\{"), "core.try_qmark"),
    (re.compile(r"\?\s*(?:$|[)\],;])"), "core.try_qmark"),
    (re.compile(r"\bif\b.+\bis\b"), "core.if_is"),
    (re.compile(r"\bif\b"), "core.if"),
    (re.compile(r"\bfor\b.+\bin\b"), "core.for"),
    (re.compile(r"\bmove\s+"), "core.move"),
    (re.compile(r"\bmut\s+"), "core.mut"),
    (re.compile(r"\blet\s+"), "core.let"),
    (re.compile(r"\bpub\s+fn\b"), "core.pub"),
    (re.compile(r"\bpriv\s+fn\b"), "core.priv"),
    (re.compile(r"\bfn\s+"), "core.fn"),
    (re.compile(r"\bassert\b"), "core.assert"),
    (re.compile(r"\btest\s+\""), "core.test"),
    (re.compile(r"\bstruct\s+"), "core.struct"),
    (re.compile(r"\benum\s+"), "core.enum"),
    (re.compile(r"\bconst\s+"), "core.const"),
]


def _max_riesgo(a: str, b: str) -> str:
    return a if ORDEN_RIESGO.get(a, 0) >= ORDEN_RIESGO.get(b, 0) else b


def _normalizar_id(nombre: str) -> str:
    idx = nombre.find("(")
    return nombre[:idx].strip() if idx != -1 else nombre.strip()


def _slug_fn(fn: dict[str, Any]) -> str:
    base = f"{fn.get('namespace') or 'global'}-{fn['nombre']}-L{fn['linea_inicio']}"
    return re.sub(r"[^a-zA-Z0-9_-]+", "-", base).strip("-").lower()


def cargar_diccionario(
    nucleo_path: Path = NUCLEO_PATH, libreria_path: Path = LIBRERIA_PATH
) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    nucleo_raw = yaml.safe_load(nucleo_path.read_text(encoding="utf-8")) or []
    libreria_raw = yaml.safe_load(libreria_path.read_text(encoding="utf-8")) or []
    nucleo = {e["id"]: e for e in nucleo_raw if isinstance(e, dict) and "id" in e}
    libreria = {e["id"]: e for e in libreria_raw if isinstance(e, dict) and "id" in e}
    return nucleo, libreria


def _buscar_entrada(
    clave: str,
    nucleo: dict[str, dict[str, Any]],
    libreria: dict[str, dict[str, Any]],
) -> dict[str, Any] | None:
    norm = _normalizar_id(clave)
    if norm in libreria:
        return libreria[norm]
    if norm in nucleo:
        return nucleo[norm]
    # Intentar prefijos de método/servicio más largos (p.ej. http.ClientRequest.post(...).with_json_body -> http.ClientRequest.post)
    partes = norm.split(".")
    for k in range(len(partes) - 1, 0, -1):
        cand = ".".join(partes[:k])
        if cand in libreria:
            return libreria[cand]
    return None


def _calcular_riesgos(
    datos: dict[str, Any],
    nucleo: dict[str, dict[str, Any]],
    libreria: dict[str, dict[str, Any]],
) -> tuple[dict[int, str], dict[str, list[int]]]:
    """Calcula el riesgo de cada función propagando transitivamente el riesgo de llamadas internas."""
    funciones = datos.get("funciones", [])
    servicios_ext_nombres = {s["nombre"] for s in datos.get("servicios_externos", []) if s.get("extern")}
    nombre_a_indices: dict[str, list[int]] = {}
    for idx, fn in enumerate(funciones):
        nombre_a_indices.setdefault(fn["nombre"], []).append(idx)

    riesgos: dict[int, str] = {}
    for idx, fn in enumerate(funciones):
        r = "verde"
        # Parámetros mutables -> ámbar (core.mut)
        if any(p.get("mut") for p in fn.get("parametros", [])):
            r = _max_riesgo(r, nucleo.get("core.mut", {}).get("riesgo", "ambar"))
        # Efectos declarados
        for ef in fn.get("efectos", []):
            clase = ef.get("clase", "")
            nombre = _normalizar_id(ef.get("nombre", ""))
            if clase == "extern_service" or nombre in servicios_ext_nombres:
                r = _max_riesgo(r, nucleo.get("core.extern_service", {}).get("riesgo", "rojo"))
                continue
            entry = _buscar_entrada(nombre, nucleo, libreria)
            if entry is not None:
                r = _max_riesgo(r, entry["riesgo"])
        # Llamadas directas a librería o servicios externos
        for call in fn.get("llama_a", []):
            raiz = call.split(".")[0]
            if raiz in servicios_ext_nombres:
                r = _max_riesgo(r, nucleo.get("core.extern_service", {}).get("riesgo", "rojo"))
                continue
            entry = _buscar_entrada(call, nucleo, libreria)
            if entry is not None:
                r = _max_riesgo(r, entry["riesgo"])
        riesgos[idx] = r

    # Propagación transitiva por punto fijo (resiste recursión y ciclos)
    cambio = True
    while cambio:
        cambio = False
        for idx, fn in enumerate(funciones):
            actual = riesgos[idx]
            for call in fn.get("llama_a", []):
                for dest_idx in nombre_a_indices.get(call, []):
                    nuevo = _max_riesgo(actual, riesgos[dest_idx])
                    if nuevo != actual:
                        actual = nuevo
                        riesgos[idx] = actual
                        cambio = True

    return riesgos, nombre_a_indices


def _explicar_linea(
    linea_txt: str,
    nucleo: dict[str, dict[str, Any]],
    libreria: dict[str, dict[str, Any]],
    servicios_ext: set[str],
    funciones_locales: set[str],
    libreria_ordenada: list[str],
) -> tuple[list[str], bool]:
    """Devuelve (lista de frases del diccionario, traducida_bool) para una línea de código."""
    stripped = linea_txt.strip()
    # Líneas puramente estructurales (llaves sueltas, vacías o comentarios) no son huecos
    if not stripped or stripped in ("{", "}", "})", "},", "};", ")", "])") or stripped.startswith("//"):
        return [], True

    frases: list[str] = []
    vistas: set[str] = set()

    def agregar(frase: str) -> None:
        if frase and frase not in vistas:
            vistas.add(frase)
            frases.append(frase)

    # 1. Coincidencia con entradas de librería (más largas primero para precisión)
    for lib_id in libreria_ordenada:
        if lib_id in stripped:
            agregar(f"`{lib_id}`: {libreria[lib_id]['frase']}")

    # 2. Llamadas a servicios externos declarados en el fichero
    for svc in sorted(servicios_ext):
        if f"{svc}." in stripped or f"{{ {svc} }}" in stripped:
            agregar(f"`{svc}` (extern service): {nucleo['core.extern_service']['frase']}")

    # 3. Reglas del núcleo del lenguaje
    for patron, core_id in REGLAS_NUCLEO_LINEA:
        if core_id in nucleo and patron.search(stripped):
            agregar(nucleo[core_id]["frase"])

    # 4. Llamada a función local del mismo fichero
    if not frases:
        for fn_name in sorted(funciones_locales):
            if re.search(rf"\b{re.escape(fn_name)}\s*\(", stripped):
                agregar(f"Llama a `{fn_name}` (definida en este fichero).")

    return frases, len(frases) > 0


def componer_analisis(
    datos: dict[str, Any],
    codigo_fuente: str,
    nucleo: dict[str, dict[str, Any]],
    libreria: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    """Construye la estructura intermedia determinista a partir de la cual se renderizan MD y HTML."""
    lineas_src = codigo_fuente.splitlines()
    riesgos, nombre_a_indices = _calcular_riesgos(datos, nucleo, libreria)
    servicios_ext_nombres = {s["nombre"] for s in datos.get("servicios_externos", []) if s.get("extern")}
    funciones = datos.get("funciones", [])
    funciones_locales = {f["nombre"] for f in funciones}
    libreria_ordenada = sorted(libreria.keys(), key=len, reverse=True)

    # Riesgo máximo y conjunto de efectos del fichero
    riesgo_max = "verde"
    if servicios_ext_nombres:
        riesgo_max = _max_riesgo(riesgo_max, nucleo.get("core.extern_service", {}).get("riesgo", "rojo"))
    efectos_fichero: list[str] = []
    efectos_vistos: set[str] = set()

    sin_traducir: list[dict[str, Any]] = []
    desconocidos_totales: list[dict[str, Any]] = list(datos.get("desconocidos", []))

    funciones_compuestas: list[dict[str, Any]] = []
    slug_por_idx = {idx: _slug_fn(fn) for idx, fn in enumerate(funciones)}

    for idx, fn in enumerate(funciones):
        riesgo_fn = riesgos[idx]
        riesgo_max = _max_riesgo(riesgo_max, riesgo_fn)
        desconocidos_totales.extend(fn.get("desconocidos", []))

        efectos_det: list[dict[str, Any]] = []
        for ef in fn.get("efectos", []):
            clase = ef["clase"]
            nombre = ef["nombre"]
            norm = _normalizar_id(nombre)
            if norm not in efectos_vistos:
                efectos_vistos.add(norm)
                efectos_fichero.append(norm)

            if clase == "extern_service" or norm in servicios_ext_nombres:
                entry = nucleo.get("core.extern_service")
            else:
                entry = _buscar_entrada(norm, nucleo, libreria)

            if entry is not None:
                efectos_det.append(
                    {
                        "clase": clase,
                        "nombre": nombre,
                        "riesgo": entry["riesgo"],
                        "frase": entry["frase"],
                        "traducido": True,
                    }
                )
            else:
                efectos_det.append(
                    {
                        "clase": clase,
                        "nombre": nombre,
                        "riesgo": "verde",
                        "frase": "sin traducir",
                        "traducido": False,
                    }
                )

        llamadas_det: list[dict[str, Any]] = []
        for call in fn.get("llama_a", []):
            dest_indices = nombre_a_indices.get(call, [])
            if dest_indices:
                llamadas_det.append(
                    {
                        "nombre": call,
                        "ancla": slug_por_idx[dest_indices[0]],
                        "riesgo": riesgos[dest_indices[0]],
                        "frase": "Función definida en este fichero.",
                    }
                )
            else:
                entry = _buscar_entrada(call, nucleo, libreria)
                if entry is not None:
                    llamadas_det.append(
                        {
                            "nombre": call,
                            "ancla": None,
                            "riesgo": entry["riesgo"],
                            "frase": entry["frase"],
                        }
                    )
                elif call.split(".")[0] in servicios_ext_nombres:
                    llamadas_det.append(
                        {
                            "nombre": call,
                            "ancla": None,
                            "riesgo": "rojo",
                            "frase": nucleo["core.extern_service"]["frase"],
                        }
                    )
                else:
                    llamadas_det.append(
                        {
                            "nombre": call,
                            "ancla": None,
                            "riesgo": None,
                            "frase": "sin traducir",
                        }
                    )

        # Explicación línea a línea del rango [linea_inicio, linea_fin]
        lineas_det: list[dict[str, Any]] = []
        inicio = max(1, int(fn["linea_inicio"]))
        fin = min(len(lineas_src), int(fn["linea_fin"]))
        for num in range(inicio, fin + 1):
            raw = lineas_src[num - 1]
            if not raw.strip():
                continue
            frases, ok = _explicar_linea(
                raw,
                nucleo,
                libreria,
                servicios_ext_nombres,
                funciones_locales,
                libreria_ordenada,
            )
            if not ok:
                sin_traducir.append(
                    {"linea": num, "funcion": fn["nombre"], "codigo": raw.strip()}
                )
                lineas_det.append(
                    {"linea": num, "codigo": raw.rstrip(), "explicacion": "sin traducir", "traducida": False}
                )
            else:
                expl = " · ".join(frases) if frases else ""
                lineas_det.append(
                    {"linea": num, "codigo": raw.rstrip(), "explicacion": expl, "traducida": True}
                )

        # Resumen de una línea basado estrictamente en hechos
        if efectos_det:
            resumen_ef = ", ".join(f"{e['clase']}:{e['nombre']}" for e in efectos_det[:3])
            if len(efectos_det) > 3:
                resumen_ef += f" (+{len(efectos_det) - 3})"
        else:
            resumen_ef = "sin efectos declarados"

        # Etiquetas de efecto canónicas para filtros HTML y buscador
        efectos_tags: set[str] = set()
        for ef in fn.get("efectos", []):
            clase = ef.get("clase", "")
            norm = _normalizar_id(ef.get("nombre", ""))
            if clase == "extern_service" or norm in servicios_ext_nombres:
                efectos_tags.update(nucleo.get("core.extern_service", {}).get("efectos", []))
            else:
                entry = _buscar_entrada(norm, nucleo, libreria)
                if entry is not None:
                    efectos_tags.update(entry.get("efectos", []))
        for call in fn.get("llama_a", []):
            entry = _buscar_entrada(call, nucleo, libreria)
            if entry is not None:
                efectos_tags.update(entry.get("efectos", []))

        funciones_compuestas.append(
            {
                "slug": slug_por_idx[idx],
                "nombre": fn["nombre"],
                "namespace": fn.get("namespace"),
                "visibilidad": fn.get("visibilidad"),
                "linea_inicio": fn["linea_inicio"],
                "linea_fin": fn["linea_fin"],
                "riesgo": riesgo_fn,
                "efectos_tags": sorted(efectos_tags),
                "parametros": fn.get("parametros", []),
                "devuelve": fn.get("devuelve"),
                "efectos": efectos_det,
                "llamadas": llamadas_det,
                "lineas": lineas_det,
                "resumen_corto": resumen_ef,
            }
        )

    return {
        "fichero": datos["fichero"],
        "namespace": datos.get("namespace"),
        "blood_commit": datos["blood_commit"],
        "riesgo_max": riesgo_max,
        "efectos_fichero": efectos_fichero,
        "servicios_externos": datos.get("servicios_externos", []),
        "funciones": funciones_compuestas,
        "desconocidos": desconocidos_totales,
        "sin_traducir": sin_traducir,
        "frase_extern_service": nucleo["core.extern_service"]["frase"],
    }


def render_markdown(comp: dict[str, Any]) -> str:
    out: list[str] = []
    ns = comp["namespace"] or "(sin namespace)"
    n_fn = len(comp["funciones"])
    n_svc = len(comp["servicios_externos"])
    ef_txt = ", ".join(f"`{e}`" for e in comp["efectos_fichero"]) if comp["efectos_fichero"] else "ninguno"

    out.append(f"# Blood Clear — `{comp['fichero']}`")
    out.append("")
    out.append(f"- **Fichero:** `{comp['fichero']}`")
    out.append(f"- **Namespace:** `{ns}`")
    out.append(f"- **Commit de Blood:** `{comp['blood_commit']}`")
    out.append("")
    out.append(
        f"> **Resumen:** {n_fn} función(es), {n_svc} servicio(s) externo(s) · "
        f"Efectos: {ef_txt} · Riesgo máximo: **{ETIQUETA_RIESGO[comp['riesgo_max']]}**"
    )
    out.append("")

    if comp["servicios_externos"]:
        out.append("## Servicios externos")
        out.append("")
        for svc in comp["servicios_externos"]:
            vis = f"`{svc['visibilidad']}` " if svc.get("visibilidad") else ""
            out.append(
                f"- {ETIQUETA_RIESGO['rojo']} {vis}`extern service {svc['nombre']}` "
                f"(L{svc['linea_inicio']}–L{svc['linea_fin']}): {comp['frase_extern_service']}"
            )
            for m in svc.get("metodos", []):
                params = ", ".join(
                    f"{'mut ' if p.get('mut') else ''}{p['nombre']}: {p['tipo']}"
                    for p in m.get("parametros", [])
                )
                ret = f" -> {m['devuelve']}" if m.get("devuelve") else ""
                out.append(f"  - `{m['nombre']}({params}){ret}` (L{m['linea_inicio']})")
        out.append("")

    out.append("## Funciones")
    out.append("")
    if not comp["funciones"]:
        out.append("Sin funciones declaradas en este fichero.")
        out.append("")
    else:
        for fn in comp["funciones"]:
            out.append(f"<a id=\"{fn['slug']}\"></a>")
            out.append(
                f"### {ETIQUETA_RIESGO[fn['riesgo']]} `{fn['nombre']}` "
                f"(L{fn['linea_inicio']}–L{fn['linea_fin']})"
            )
            out.append("")
            out.append(f"*{fn['resumen_corto']}*")
            out.append("")
            if fn["parametros"]:
                p_txt = ", ".join(
                    f"`{'mut ' if p.get('mut') else ''}{p['nombre']}: {p['tipo']}`"
                    for p in fn["parametros"]
                )
            else:
                p_txt = "ninguno"
            ret_txt = f"`{fn['devuelve']}`" if fn["devuelve"] else "nada (`null`)"
            out.append(f"- **Qué entra:** {p_txt}")
            out.append(f"- **Qué devuelve:** {ret_txt}")

            if fn["efectos"]:
                out.append("- **Efectos declarados:**")
                for ef in fn["efectos"]:
                    out.append(
                        f"  - {ETIQUETA_RIESGO[ef['riesgo']]} `{ef['clase']}:{ef['nombre']}` — {ef['frase']}"
                    )
            else:
                out.append("- **Efectos declarados:** ninguno")

            if fn["llamadas"]:
                out.append("- **A quién llama:**")
                for call in fn["llamadas"]:
                    if call["ancla"]:
                        out.append(
                            f"  - [{call['nombre']}](#{call['ancla']}) ({ETIQUETA_RIESGO[call['riesgo']]}) — {call['frase']}"
                        )
                    else:
                        badge = f" ({ETIQUETA_RIESGO[call['riesgo']]})" if call["riesgo"] else ""
                        out.append(f"  - `{call['nombre']}`{badge} — {call['frase']}")
            else:
                out.append("- **A quién llama:** ninguna llamada")

            out.append("")
            out.append("<details>")
            out.append(f"<summary>Línea a línea ({len(fn['lineas'])} líneas)</summary>")
            out.append("")
            out.append("| Línea | Código Blood | Explicación en castellano |")
            out.append("| ---: | :--- | :--- |")
            for ln in fn["lineas"]:
                cod = ln["codigo"].replace("|", "\\|").replace("`", "\\`")
                exp = ln["explicacion"].replace("|", "\\|")
                if not ln["traducida"]:
                    exp = "**sin traducir**"
                elif not exp:
                    exp = "—"
                out.append(f"| {ln['linea']} | `{cod}` | {exp} |")
            out.append("")
            out.append("</details>")
            out.append("")

    out.append("## Cierre y cobertura")
    out.append("")
    if not comp["desconocidos"] and not comp["sin_traducir"]:
        out.append("sin huecos")
    else:
        if comp["desconocidos"]:
            out.append("### Desconocidos del lector")
            for d in comp["desconocidos"]:
                out.append(f"- L{d['linea']} (`{d['tipo']}`): `{d['fragmento']}`")
            out.append("")
        if comp["sin_traducir"]:
            out.append(f"### Líneas sin traducir ({len(comp['sin_traducir'])})")
            for st in comp["sin_traducir"]:
                out.append(f"- L{st['linea']} (`{st['funcion']}`): `{st['codigo']}` — sin traducir")
            out.append("")

    return "\n".join(out).rstrip() + "\n"


def render_html(comp: dict[str, Any]) -> str:
    esc = html.escape
    ns = comp["namespace"] or "(sin namespace)"
    n_fn = len(comp["funciones"])
    n_svc = len(comp["servicios_externos"])
    ef_txt = ", ".join(comp["efectos_fichero"]) if comp["efectos_fichero"] else "ninguno"

    css = """
    :root { --bg:#0d1117; --panel:#161b22; --border:#30363d; --text:#e6edf3; --muted:#8b949e;
            --verde:#2ea043; --ambar:#d29922; --rojo:#f85149; --accent:#58a6ff; }
    * { box-sizing:border-box; }
    body { margin:0; padding:24px; background:var(--bg); color:var(--text);
           font:15px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif; max-width:1120px; margin-inline:auto; }
    h1,h2,h3 { margin:0 0 12px; }
    code { font-family:ui-monospace,SFMono-Regular,Menlo,monospace; background:#1f2630; padding:2px 5px; border-radius:4px; font-size:0.9em; }
    a { color:var(--accent); text-decoration:none; }
    a:hover { text-decoration:underline; }
    .card { background:var(--panel); border:1px solid var(--border); border-radius:10px; padding:16px 18px; margin-bottom:16px; }
    .meta { display:flex; flex-wrap:wrap; gap:14px; color:var(--muted); font-size:0.92em; margin-bottom:10px; }
    .badge { display:inline-block; padding:2px 8px; border-radius:999px; font-weight:600; font-size:0.82em; }
    .badge-verde { background:rgba(46,160,67,.18); color:#56d364; border:1px solid rgba(46,160,67,.45); }
    .badge-ambar { background:rgba(210,153,34,.18); color:#e3b341; border:1px solid rgba(210,153,34,.45); }
    .badge-rojo { background:rgba(248,81,73,.18); color:#ff7b72; border:1px solid rgba(248,81,73,.45); }
    .badge-none { background:#21262d; color:var(--muted); border:1px solid var(--border); }
    details.fn { background:var(--panel); border:1px solid var(--border); border-radius:10px; margin-bottom:10px; overflow:hidden; }
    details.fn > summary { cursor:pointer; padding:12px 16px; display:flex; flex-wrap:wrap; align-items:center; gap:10px; list-style:none; }
    details.fn > summary::-webkit-details-marker { display:none; }
    details.fn[open] > summary { border-bottom:1px solid var(--border); }
    .fn-body { padding:14px 16px; }
    .fn-summary-text { color:var(--muted); font-size:0.9em; }
    table { width:100%; border-collapse:collapse; margin-top:10px; font-size:0.9em; }
    th,td { border-top:1px solid var(--border); padding:6px 8px; text-align:left; vertical-align:top; }
    th { color:var(--muted); font-weight:600; }
    .untranslated { color:#ff7b72; font-weight:600; }
    ul { margin:6px 0 10px 20px; padding:0; }
    .filtros { display:flex; flex-wrap:wrap; gap:8px; align-items:center; margin-bottom:14px; }
    .filtros button, .filtros select, .filtros input {
      background:#0d1117; color:var(--text); border:1px solid var(--border);
      border-radius:6px; padding:5px 10px; font-size:0.88em; cursor:pointer;
    }
    .filtros button.activo { border-color:var(--accent); color:var(--accent); }
    .filtros input { cursor:text; min-width:190px; }
    .contador { margin-left:auto; color:var(--muted); font-size:0.88em; }
    """

    def badge_html(riesgo: str | None) -> str:
        if not riesgo:
            return '<span class="badge badge-none">sin clasificar</span>'
        return f'<span class="badge badge-{esc(riesgo)}">{esc(ETIQUETA_RIESGO[riesgo])}</span>'

    partes: list[str] = [
        "<!DOCTYPE html>",
        '<html lang="es">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>Blood Clear — {esc(comp['fichero'])}</title>",
        f"<style>{css}</style>",
        "</head>",
        "<body>",
        '<header class="card">',
        f"<h1>Blood Clear — <code>{esc(comp['fichero'])}</code></h1>",
        '<div class="meta">',
        f"<span><strong>Namespace:</strong> <code>{esc(ns)}</code></span>",
        f"<span><strong>Commit Blood:</strong> <code>{esc(comp['blood_commit'])}</code></span>",
        "</div>",
        f"<p><strong>Resumen:</strong> {n_fn} función(es), {n_svc} servicio(s) externo(s) · "
        f"Efectos: <code>{esc(ef_txt)}</code> · Riesgo máximo: {badge_html(comp['riesgo_max'])}</p>",
        "</header>",
    ]

    if comp["servicios_externos"]:
        partes.append('<section class="card">')
        partes.append("<h2>Servicios externos</h2><ul>")
        for svc in comp["servicios_externos"]:
            partes.append(
                f"<li>{badge_html('rojo')} <code>extern service {esc(svc['nombre'])}</code> "
                f"(L{svc['linea_inicio']}–L{svc['linea_fin']}): {esc(comp['frase_extern_service'])}</li>"
            )
        partes.append("</ul></section>")

    partes.append("<section>")
    partes.append("<h2>Funciones</h2>")
    if not comp["funciones"]:
        partes.append('<div class="card">Sin funciones declaradas en este fichero.</div>')
    else:
        todos_tags = sorted({t for fn in comp["funciones"] for t in fn.get("efectos_tags", [])})
        opts = "".join(f'<option value="{esc(t)}">{esc(t)}</option>' for t in todos_tags)
        partes.append(
            '<div class="card filtros" id="barra-filtros">'
            '<button type="button" data-riesgo="" class="activo">Todos</button>'
            '<button type="button" data-riesgo="rojo">🔴 Rojo</button>'
            '<button type="button" data-riesgo="ambar">🟡 Ámbar</button>'
            '<button type="button" data-riesgo="verde">🟢 Verde</button>'
            f'<select id="filtro-efecto" aria-label="Filtrar por efecto"><option value="">Todos los efectos</option>{opts}</select>'
            '<input id="filtro-texto" type="search" placeholder="Buscar función o llamada...">'
            f'<span class="contador" id="contador-fns">{n_fn} de {n_fn}</span>'
            "</div>"
        )
        for fn in comp["funciones"]:
            open_attr = " open" if n_fn <= 5 else ""
            tags_attr = " ".join(fn.get("efectos_tags", []))
            calls_attr = " ".join(c["nombre"] for c in fn.get("llamadas", []))
            partes.append(
                f'<details class="fn" id="{esc(fn["slug"])}" '
                f'data-riesgo="{esc(fn["riesgo"])}" '
                f'data-efectos="{esc(tags_attr)}" '
                f'data-texto="{esc((fn["nombre"] + " " + calls_attr).lower())}"{open_attr}>'
            )
            partes.append(
                f"<summary>{badge_html(fn['riesgo'])} "
                f"<code>{esc(fn['nombre'])}</code> "
                f"<span class=\"fn-summary-text\">(L{fn['linea_inicio']}–L{fn['linea_fin']}) · {esc(fn['resumen_corto'])}</span>"
                "</summary>"
            )
            partes.append('<div class="fn-body">')
            if fn["parametros"]:
                p_html = ", ".join(
                    f"<code>{esc(('mut ' if p.get('mut') else '') + p['nombre'] + ': ' + p['tipo'])}</code>"
                    for p in fn["parametros"]
                )
            else:
                p_html = "ninguno"
            ret_html = f"<code>{esc(fn['devuelve'])}</code>" if fn["devuelve"] else "nada (<code>null</code>)"
            partes.append(f"<p><strong>Qué entra:</strong> {p_html} · <strong>Qué devuelve:</strong> {ret_html}</p>")

            if fn["efectos"]:
                partes.append("<p><strong>Efectos declarados:</strong></p><ul>")
                for ef in fn["efectos"]:
                    partes.append(
                        f"<li>{badge_html(ef['riesgo'])} <code>{esc(ef['clase'] + ':' + ef['nombre'])}</code> — {esc(ef['frase'])}</li>"
                    )
                partes.append("</ul>")
            else:
                partes.append("<p><strong>Efectos declarados:</strong> ninguno</p>")

            if fn["llamadas"]:
                partes.append("<p><strong>A quién llama:</strong></p><ul>")
                for call in fn["llamadas"]:
                    if call["ancla"]:
                        partes.append(
                            f'<li><a href="#{esc(call["ancla"])}"><code>{esc(call["nombre"])}</code></a> '
                            f"{badge_html(call['riesgo'])} — {esc(call['frase'])}</li>"
                        )
                    else:
                        partes.append(
                            f"<li><code>{esc(call['nombre'])}</code> {badge_html(call['riesgo'])} — {esc(call['frase'])}</li>"
                        )
                partes.append("</ul>")
            else:
                partes.append("<p><strong>A quién llama:</strong> ninguna llamada</p>")

            partes.append("<table><thead><tr><th>Línea</th><th>Código Blood</th><th>Explicación en castellano</th></tr></thead><tbody>")
            for ln in fn["lineas"]:
                if not ln["traducida"]:
                    exp_html = '<span class="untranslated">sin traducir</span>'
                elif not ln["explicacion"]:
                    exp_html = "—"
                else:
                    exp_html = esc(ln["explicacion"])
                partes.append(
                    f"<tr><td>{ln['linea']}</td><td><code>{esc(ln['codigo'])}</code></td><td>{exp_html}</td></tr>"
                )
            partes.append("</tbody></table></div></details>")
    partes.append("</section>")

    partes.append('<footer class="card"><h2>Cierre y cobertura</h2>')
    if not comp["desconocidos"] and not comp["sin_traducir"]:
        partes.append("<p>sin huecos</p>")
    else:
        if comp["desconocidos"]:
            partes.append("<h3>Desconocidos del lector</h3><ul>")
            for d in comp["desconocidos"]:
                partes.append(f"<li>L{d['linea']} (<code>{esc(d['tipo'])}</code>): <code>{esc(d['fragmento'])}</code></li>")
            partes.append("</ul>")
        if comp["sin_traducir"]:
            partes.append(f"<h3>Líneas sin traducir ({len(comp['sin_traducir'])})</h3><ul>")
            for st in comp["sin_traducir"]:
                partes.append(
                    f"<li>L{st['linea']} (<code>{esc(st['funcion'])}</code>): <code>{esc(st['codigo'])}</code> — "
                    '<span class="untranslated">sin traducir</span></li>'
                )
            partes.append("</ul>")
    partes.append("</footer>")
    if comp["funciones"]:
        partes.append(
            "<script>"
            "(function(){var r='',ef=document.getElementById('filtro-efecto'),"
            "tx=document.getElementById('filtro-texto'),ct=document.getElementById('contador-fns'),"
            "btns=document.querySelectorAll('#barra-filtros button[data-riesgo]'),"
            "fns=document.querySelectorAll('details.fn');"
            "function aplicar(){var e=ef?ef.value:'',q=(tx?tx.value:'').trim().toLowerCase(),v=0;"
            "fns.forEach(function(el){var ok=(!r||el.dataset.riesgo===r)&&"
            "(!e||(el.dataset.efectos||'').split(' ').indexOf(e)!==-1)&&"
            "(!q||(el.dataset.texto||'').indexOf(q)!==-1);"
            "el.style.display=ok?'':'none';if(ok)v++;});"
            "if(ct)ct.textContent=v+' de '+fns.length;}"
            "btns.forEach(function(b){b.addEventListener('click',function(){"
            "r=b.dataset.riesgo;btns.forEach(function(x){x.classList.toggle('activo',x===b);});aplicar();});});"
            "if(ef)ef.addEventListener('change',aplicar);"
            "if(tx)tx.addEventListener('input',aplicar);"
            "})();"
            "</script>"
        )
    partes.append("</body></html>\n")
    return "\n".join(partes)


def componer_fichero(path: Path) -> tuple[str, str, dict[str, Any]]:
    lang = cargar_lenguaje()
    parser = tree_sitter.Parser(lang)
    blood_commit = leer_blood_commit()
    datos = leer_fichero(path, parser, blood_commit)
    nucleo, libreria = cargar_diccionario()
    codigo = path.read_text(encoding="utf-8")
    comp = componer_analisis(datos, codigo, nucleo, libreria)
    return render_markdown(comp), render_html(comp), comp


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Blood Clear — Compositor determinista Markdown/HTML (Fase 3)"
    )
    ap.add_argument("fichero", type=Path, help="Fichero .blood a explicar")
    ap.add_argument("--out-dir", type=Path, default=None, help="Directorio donde escribir .md y .html")
    ap.add_argument("--formato", choices=("md", "html", "ambos"), default="ambos")
    args = ap.parse_args(argv)

    md, html_doc, _ = componer_fichero(args.fichero)
    if args.out_dir is not None:
        args.out_dir.mkdir(parents=True, exist_ok=True)
        try:
            rel = args.fichero.resolve().relative_to((REPO_ROOT / "ejemplos").resolve())
            stem = str(rel.with_suffix("")).replace("/", "-")
        except ValueError:
            stem = args.fichero.stem
        if args.formato in ("md", "ambos"):
            (args.out_dir / f"{stem}.md").write_text(md, encoding="utf-8")
        if args.formato in ("html", "ambos"):
            (args.out_dir / f"{stem}.html").write_text(html_doc, encoding="utf-8")
    else:
        if args.formato == "html":
            print(html_doc, end="")
        else:
            print(md, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
