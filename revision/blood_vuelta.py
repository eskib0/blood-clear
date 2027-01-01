#!/usr/bin/env python3
"""Blood Clear — Fase 4 (Parte 3): Ciclo de vuelta verificada.

Registra una corrección pedida en castellano, compara el fichero `.blood` antes y
después de que el agente la aplique, retraduce con el pipeline determinista
(Lector + Diccionario + Compositor) y entrega el informe de antes/después con
alerta explícita si sube el semáforo de riesgo. Nada se da por corregido sin
retraducción verificada.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from compositor.blood_compositor import componer_fichero  # noqa: E402
from revision.blood_diff import comparar_composiciones, render_diff_markdown  # noqa: E402


def verificar_vuelta(
    antes_path: Path,
    despues_path: Path,
    correccion_es: str,
    objetivo: str = "(fichero completo)",
) -> tuple[dict[str, Any], str]:
    """Retraduce antes y después con el pipeline determinista y devuelve informe de aprobación."""
    _, _, comp_a = componer_fichero(antes_path)
    md_d, html_d, comp_d = componer_fichero(despues_path)
    diff = comparar_composiciones(comp_a, comp_d)

    cabecera = [
        "# Blood Clear — Verificación de corrección (La vuelta)",
        "",
        f"- **Objetivo:** `{objetivo}`",
        f"- **Corrección pedida en castellano:** «{correccion_es.strip()}»",
        f"- **Estado de revisión:** {'⚠️ SUBE RIESGO — REQUIERE APROBACIÓN O REVERTIR' if diff['requiere_aprobacion'] else '✅ RETRADUCCIÓN VERIFICADA SIN SUBIDA DE RIESGO'}",
        "",
    ]
    informe = "\n".join(cabecera) + render_diff_markdown(diff)
    resultado = {
        "objetivo": objetivo,
        "correccion_es": correccion_es.strip(),
        "diff": diff,
        "md_despues": md_d,
        "html_despues": html_d,
        "aprobacion_requerida": diff["requiere_aprobacion"],
    }
    return resultado, informe


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Blood Clear — Verificación de corrección en castellano (Fase 4)"
    )
    ap.add_argument("antes", type=Path, help="Copia del fichero .blood antes del cambio")
    ap.add_argument("despues", type=Path, help="Fichero .blood después de aplicar la corrección")
    ap.add_argument("--correccion", "-c", required=True, help="Corrección pedida en castellano")
    ap.add_argument("--objetivo", "-o", default="(fichero completo)", help="Función o línea revisada")
    args = ap.parse_args(argv)

    _, informe = verificar_vuelta(args.antes, args.despues, args.correccion, args.objetivo)
    print(informe, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
