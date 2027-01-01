#!/usr/bin/env python3
"""Blood Clear — Fase 5: Auditoría determinista de código Blood generado por IA.

Pasa el fichero `.blood` escrito por el modelo local por Lector + Diccionario +
Compositor y dispara alertas bloqueantes si:
- Hay nodos `ERROR` / `desconocidos` del parser oficial tree-sitter.
- Aparece cualquier efecto no autorizado por el usuario (p.ej. `red`, `inseguro`,
  `borrado`, `procesos`, `ffi`) o `std.Unsafe` sin permiso expreso.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from compositor.blood_compositor import ETIQUETA_RIESGO, componer_fichero  # noqa: E402


def auditar_propuesta(
    fichero: Path,
    efectos_permitidos: set[str] | None = None,
    out_dir: Path | None = None,
) -> dict[str, Any]:
    permitidos = {e.strip().lower() for e in (efectos_permitidos or set()) if e.strip()}
    md, html_doc, comp = componer_fichero(fichero)

    alertas: list[str] = []
    if comp["desconocidos"]:
        for d in comp["desconocidos"]:
            alertas.append(
                f"ERROR DE PARSEO (L{d['linea']}, {d['tipo']}): `{d['fragmento']}`"
            )

    efectos_no_pedidos: list[dict[str, Any]] = []
    for fn in comp["funciones"]:
        tags = set(fn.get("efectos_tags", []))
        no_autorizados = sorted(tags - permitidos)
        if no_autorizados:
            efectos_no_pedidos.append(
                {
                    "funcion": fn["nombre"],
                    "linea": fn["linea_inicio"],
                    "riesgo": fn["riesgo"],
                    "efectos_no_autorizados": no_autorizados,
                }
            )
            alertas.append(
                f"EFECTO NO PEDIDO en `{fn['nombre']}` (L{fn['linea_inicio']}, "
                f"{ETIQUETA_RIESGO[fn['riesgo']]}): {', '.join(no_autorizados)}"
            )

    if out_dir is not None:
        out_dir.mkdir(parents=True, exist_ok=True)
        stem = fichero.stem
        (out_dir / f"{stem}.md").write_text(md, encoding="utf-8")
        (out_dir / f"{stem}.html").write_text(html_doc, encoding="utf-8")

    return {
        "fichero": str(fichero),
        "aprobado_automatico": len(alertas) == 0,
        "riesgo_max": comp["riesgo_max"],
        "funciones": len(comp["funciones"]),
        "desconocidos": len(comp["desconocidos"]),
        "sin_traducir": len(comp["sin_traducir"]),
        "alertas": alertas,
        "efectos_no_pedidos": efectos_no_pedidos,
        "md": md,
        "html": html_doc,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Audita un fichero .blood generado por IA con el pipeline determinista"
    )
    ap.add_argument("fichero", type=Path, help="Fichero .blood a auditar")
    ap.add_argument(
        "--permitir",
        default="",
        help="Lista separada por comas de efectos autorizados (p.ej. 'consola,reloj')",
    )
    ap.add_argument("--out-dir", type=Path, default=None, help="Dónde guardar el informe MD y HTML")
    args = ap.parse_args(argv)

    permitidos = {x.strip() for x in args.permitir.split(",") if x.strip()}
    res = auditar_propuesta(args.fichero, permitidos, args.out_dir)

    print(
        f"Auditoría Blood Clear — {res['fichero']} | "
        f"Funciones: {res['funciones']} | Riesgo máximo: {ETIQUETA_RIESGO[res['riesgo_max']]} | "
        f"Desconocidos: {res['desconocidos']} | Sin traducir: {res['sin_traducir']}"
    )
    if res["alertas"]:
        print("🚨 ALERTAS BLOQUEANTES:")
        for a in res["alertas"]:
            print(f"  - {a}")
        return 2
    print("✅ SIN ALERTAS DE EFECTOS NO PEDIDOS (listo para revisión humana).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
