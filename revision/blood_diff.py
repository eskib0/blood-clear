#!/usr/bin/env python3
"""Blood Clear — Fase 4 (Parte 2): Comparador determinista entre versiones.

Compara dos versiones (antes y después) de un fichero `.blood`:
- Destaca PRIMERO y en grande cualquier subida de semáforo o efecto nuevo de riesgo.
- Lista funciones añadidas, eliminadas y modificadas (firma, efectos, llamadas).
- 100% determinista byte a byte.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from compositor.blood_compositor import (  # noqa: E402
    ETIQUETA_RIESGO,
    ORDEN_RIESGO,
    componer_fichero,
)

EFECTOS_CRITICOS = frozenset({"red", "borrado", "procesos", "inseguro", "ffi"})


def _clave_fn(fn: dict[str, Any]) -> str:
    ns = fn.get("namespace") or ""
    return f"{ns}.{fn['nombre']}" if ns else fn["nombre"]


def _firma_efectos(fn: dict[str, Any]) -> list[str]:
    return sorted({f"{e['clase']}:{e['nombre']}" for e in fn.get("efectos", [])})


def _firma_params(fn: dict[str, Any]) -> list[str]:
    return [
        f"{'mut ' if p.get('mut') else ''}{p['nombre']}: {p['tipo']}"
        for p in fn.get("parametros", [])
    ]


def comparar_composiciones(
    antes: dict[str, Any], despues: dict[str, Any]
) -> dict[str, Any]:
    mapa_a = {_clave_fn(f): f for f in antes.get("funciones", [])}
    mapa_d = {_clave_fn(f): f for f in despues.get("funciones", [])}

    claves_a = set(mapa_a.keys())
    claves_d = set(mapa_d.keys())

    alertas: list[dict[str, Any]] = []
    anadidas: list[dict[str, Any]] = []
    eliminadas: list[dict[str, Any]] = []
    modificadas: list[dict[str, Any]] = []
    sin_cambios = 0

    for k in sorted(claves_d - claves_a):
        fn = mapa_d[k]
        anadidas.append(
            {
                "clave": k,
                "nombre": fn["nombre"],
                "riesgo": fn["riesgo"],
                "efectos": _firma_efectos(fn),
                "efectos_tags": fn.get("efectos_tags", []),
            }
        )
        criticos = sorted(set(fn.get("efectos_tags", [])) & EFECTOS_CRITICOS)
        if fn["riesgo"] == "rojo" or criticos:
            alertas.append(
                {
                    "clave": k,
                    "motivo": f"Función nueva en {ETIQUETA_RIESGO[fn['riesgo']]}",
                    "riesgo_antes": None,
                    "riesgo_despues": fn["riesgo"],
                    "efectos_nuevos": _firma_efectos(fn),
                    "tags_criticos": criticos,
                }
            )

    for k in sorted(claves_a - claves_d):
        fn = mapa_a[k]
        eliminadas.append(
            {
                "clave": k,
                "nombre": fn["nombre"],
                "riesgo": fn["riesgo"],
            }
        )

    for k in sorted(claves_a & claves_d):
        fa, fd = mapa_a[k], mapa_d[k]
        ef_a, ef_d = set(_firma_efectos(fa)), set(_firma_efectos(fd))
        ef_nuevos = sorted(ef_d - ef_a)
        ef_quitados = sorted(ef_a - ef_d)

        tags_a = set(fa.get("efectos_tags", []))
        tags_d = set(fd.get("efectos_tags", []))
        criticos_nuevos = sorted((tags_d - tags_a) & EFECTOS_CRITICOS)

        sube_riesgo = ORDEN_RIESGO[fd["riesgo"]] > ORDEN_RIESGO[fa["riesgo"]]
        if sube_riesgo or criticos_nuevos:
            motivo = (
                f"SUBE SEMÁFORO: {ETIQUETA_RIESGO[fa['riesgo']]} → {ETIQUETA_RIESGO[fd['riesgo']]}"
                if sube_riesgo
                else f"EFECTO CRÍTICO NUEVO: {', '.join(criticos_nuevos)}"
            )
            alertas.append(
                {
                    "clave": k,
                    "motivo": motivo,
                    "riesgo_antes": fa["riesgo"],
                    "riesgo_despues": fd["riesgo"],
                    "efectos_nuevos": ef_nuevos,
                    "tags_criticos": criticos_nuevos,
                }
            )

        calls_a = [c["nombre"] for c in fa.get("llamadas", [])]
        calls_d = [c["nombre"] for c in fd.get("llamadas", [])]
        cambio_firma = (
            _firma_params(fa) != _firma_params(fd) or fa.get("devuelve") != fd.get("devuelve")
        )
        cambio_cuerpo = (
            ef_a != ef_d
            or calls_a != calls_d
            or fa["riesgo"] != fd["riesgo"]
            or [l["codigo"] for l in fa.get("lineas", [])] != [l["codigo"] for l in fd.get("lineas", [])]
        )

        if cambio_firma or cambio_cuerpo:
            modificadas.append(
                {
                    "clave": k,
                    "nombre": fd["nombre"],
                    "riesgo_antes": fa["riesgo"],
                    "riesgo_despues": fd["riesgo"],
                    "efectos_nuevos": ef_nuevos,
                    "efectos_quitados": ef_quitados,
                    "llamadas_nuevas": sorted(set(calls_d) - set(calls_a)),
                    "llamadas_quitadas": sorted(set(calls_a) - set(calls_d)),
                    "cambio_firma": cambio_firma,
                }
            )
        else:
            sin_cambios += 1

    return {
        "fichero_antes": antes["fichero"],
        "fichero_despues": despues["fichero"],
        "blood_commit": despues["blood_commit"],
        "riesgo_max_antes": antes["riesgo_max"],
        "riesgo_max_despues": despues["riesgo_max"],
        "requiere_aprobacion": len(alertas) > 0,
        "alertas": alertas,
        "anadidas": anadidas,
        "eliminadas": eliminadas,
        "modificadas": modificadas,
        "sin_cambios": sin_cambios,
    }


def render_diff_markdown(diff: dict[str, Any]) -> str:
    out: list[str] = [
        "# Blood Clear — Comparación de versiones",
        "",
        f"- **Antes:** `{diff['fichero_antes']}` ({ETIQUETA_RIESGO[diff['riesgo_max_antes']]})",
        f"- **Después:** `{diff['fichero_despues']}` ({ETIQUETA_RIESGO[diff['riesgo_max_despues']]})",
        f"- **Commit Blood:** `{diff['blood_commit']}`",
        f"- **Veredicto:** {'⚠️ REQUIERE APROBACIÓN HUMANA' if diff['requiere_aprobacion'] else '✅ SIN SUBIDA DE RIESGO'}",
        "",
    ]

    if diff["alertas"]:
        out.append("## 🚨 ALERTAS DE SEMÁFORO Y EFECTOS (REVISAR PRIMERO)")
        out.append("")
        for al in diff["alertas"]:
            ef_txt = ", ".join(f"`{e}`" for e in al["efectos_nuevos"]) if al["efectos_nuevos"] else "sin efectos nuevos declarados"
            out.append(f"- 🚨 **`{al['clave']}`** — **{al['motivo']}** · Efectos nuevos: {ef_txt}")
        out.append("")

    out.append("## Resumen de cambios")
    out.append("")
    out.append(
        f"- Añadidas: **{len(diff['anadidas'])}** · Eliminadas: **{len(diff['eliminadas'])}** · "
        f"Modificadas: **{len(diff['modificadas'])}** · Sin cambios: **{diff['sin_cambios']}**"
    )
    out.append("")

    if diff["anadidas"]:
        out.append("### Funciones añadidas")
        for fn in diff["anadidas"]:
            ef = ", ".join(f"`{e}`" for e in fn["efectos"]) if fn["efectos"] else "sin efectos"
            out.append(f"- {ETIQUETA_RIESGO[fn['riesgo']]} `{fn['clave']}` ({ef})")
        out.append("")

    if diff["eliminadas"]:
        out.append("### Funciones eliminadas")
        for fn in diff["eliminadas"]:
            out.append(f"- {ETIQUETA_RIESGO[fn['riesgo']]} `{fn['clave']}`")
        out.append("")

    if diff["modificadas"]:
        out.append("### Funciones modificadas")
        for fn in diff["modificadas"]:
            linea = (
                f"- `{fn['clave']}` ({ETIQUETA_RIESGO[fn['riesgo_antes']]} → "
                f"{ETIQUETA_RIESGO[fn['riesgo_despues']]})"
            )
            detalles: list[str] = []
            if fn["efectos_nuevos"]:
                detalles.append("efectos nuevos: " + ", ".join(f"`{e}`" for e in fn["efectos_nuevos"]))
            if fn["efectos_quitados"]:
                detalles.append("efectos quitados: " + ", ".join(f"`{e}`" for e in fn["efectos_quitados"]))
            if fn["llamadas_nuevas"]:
                detalles.append("llama ahora a: " + ", ".join(f"`{c}`" for c in fn["llamadas_nuevas"]))
            if fn["llamadas_quitadas"]:
                detalles.append("ya no llama a: " + ", ".join(f"`{c}`" for c in fn["llamadas_quitadas"]))
            if fn["cambio_firma"]:
                detalles.append("cambió la firma")
            if detalles:
                linea += " — " + "; ".join(detalles)
            out.append(linea)
        out.append("")

    return "\n".join(out).rstrip() + "\n"


def comparar_ficheros(antes_path: Path, despues_path: Path) -> tuple[dict[str, Any], str]:
    _, _, comp_a = componer_fichero(antes_path)
    _, _, comp_d = componer_fichero(despues_path)
    diff = comparar_composiciones(comp_a, comp_d)
    return diff, render_diff_markdown(diff)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Blood Clear — Comparador determinista de versiones .blood (Fase 4)"
    )
    ap.add_argument("antes", type=Path, help="Fichero .blood anterior")
    ap.add_argument("despues", type=Path, help="Fichero .blood nuevo")
    args = ap.parse_args(argv)

    _, md = comparar_ficheros(args.antes, args.despues)
    print(md, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
