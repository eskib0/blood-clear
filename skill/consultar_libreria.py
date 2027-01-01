#!/usr/bin/env python3
"""Blood Clear — Fase 5: Consulta selectiva de `diccionario/libreria.yaml`.

Pensado para modelos locales en 8 GB de VRAM (Qwen4 35B-A3B en RTX 5060):
en lugar de volcar toda la librería al prompt, devuelve solo las entradas
relevantes por módulo, efecto, riesgo o palabra clave.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
LIBRERIA_PATH = REPO_ROOT / "diccionario" / "libreria.yaml"


def consultar_libreria(
    *,
    modulo: str | None = None,
    efecto: str | None = None,
    riesgo: str | None = None,
    texto: str | None = None,
    limite: int = 12,
    libreria_path: Path = LIBRERIA_PATH,
) -> list[dict[str, Any]]:
    raw = yaml.safe_load(libreria_path.read_text(encoding="utf-8")) or []
    res: list[dict[str, Any]] = []
    mod_q = modulo.lower().strip() if modulo else None
    ef_q = efecto.lower().strip() if efecto else None
    tx_q = texto.lower().strip() if texto else None

    for entry in raw:
        if not isinstance(entry, dict):
            continue
        if entry.get("estado") == "retirada":
            continue
        eid = str(entry.get("id", ""))
        if mod_q and not eid.lower().startswith(mod_q):
            continue
        if ef_q and ef_q not in [str(e).lower() for e in entry.get("efectos", [])]:
            continue
        if riesgo and entry.get("riesgo") != riesgo:
            continue
        if tx_q:
            blob = f"{eid} {entry.get('blood', '')} {entry.get('frase', '')}".lower()
            if tx_q not in blob:
                continue
        res.append(entry)
        if len(res) >= limite:
            break
    return res


def formatear_compacto(entradas: list[dict[str, Any]]) -> str:
    if not entradas:
        return "Sin entradas en libreria.yaml para esa consulta.\n"
    lineas: list[str] = []
    for e in entradas:
        ef = ",".join(e.get("efectos", [])) or "pura"
        lineas.append(
            f"- `{e['id']}` [{e['riesgo']}|{ef}] `{e['blood']}` — {e['frase']}"
        )
    return "\n".join(lineas) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Consulta selectiva en diccionario/libreria.yaml (optimizada para 8 GB VRAM)"
    )
    ap.add_argument("--modulo", "-m", default=None, help="Prefijo de módulo (p.ej. std.sys.Net, http, std.bytes)")
    ap.add_argument("--efecto", "-e", default=None, help="Efecto (red, reloj, consola, disco-lectura, inseguro, ...)")
    ap.add_argument("--riesgo", "-r", choices=("verde", "ambar", "rojo"), default=None)
    ap.add_argument("--texto", "-t", default=None, help="Búsqueda libre en id/firma/frase")
    ap.add_argument("--limite", "-n", type=int, default=12, help="Máximo de entradas devueltas (defecto: 12)")
    args = ap.parse_args(argv)

    entradas = consultar_libreria(
        modulo=args.modulo,
        efecto=args.efecto,
        riesgo=args.riesgo,
        texto=args.texto,
        limite=args.limite,
    )
    print(formatear_compacto(entradas), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
