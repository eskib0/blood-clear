#!/usr/bin/env python3
"""Blood Clear — Fase 2: Validador del diccionario vivo.

Comprueba que `diccionario/nucleo.yaml` y `diccionario/libreria.yaml`:
1. Cumplen el esquema exacto de `esquema-diccionario.md` (ningún campo faltante o vacío).
2. No tienen IDs duplicados.
3. Respetan las reglas de riesgo (p.ej., `std.Unsafe`, `inseguro`, `borrado` siempre `rojo`).
4. Cubren el 100% de los efectos y servicios de librería (`std.*`, `http.*`, `tls.*`)
   detectados por el Lector en los ejemplos oficiales de `ejemplos/`.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
NUCLEO_PATH = REPO_ROOT / "diccionario" / "nucleo.yaml"
LIBRERIA_PATH = REPO_ROOT / "diccionario" / "libreria.yaml"
LECTOR_PATH = REPO_ROOT / "lector" / "blood_lector.py"

CAMPOS_OBLIGATORIOS = (
    "id",
    "blood",
    "capa",
    "frase",
    "efectos",
    "riesgo",
    "ejemplo",
    "desde",
    "commit",
    "estado",
)
CAPAS_VALIDAS = frozenset({"nucleo", "libreria"})
RIESGOS_VALIDOS = frozenset({"verde", "ambar", "rojo"})
ESTADOS_VALIDOS = frozenset({"vigente", "cambiada", "retirada"})
EFECTOS_VALIDOS = frozenset(
    {
        "disco-lectura",
        "disco-escritura",
        "red",
        "reloj",
        "procesos",
        "borrado",
        "consola",
        "concurrencia",
        "ffi",
        "inseguro",
    }
)
PREFIJOS_LIBRERIA = ("std.", "http.", "tls.")


def _normalizar_servicio(nombre: str) -> str:
    """Quita argumentos de constructores en `provide`, p.ej. `Foo.Bar(x)` -> `Foo.Bar`."""
    idx = nombre.find("(")
    return nombre[:idx].strip() if idx != -1 else nombre.strip()


def cargar_capa(path: Path, capa_esperada: str) -> tuple[list[dict[str, Any]], list[str]]:
    errores: list[str] = []
    if not path.exists():
        return [], [f"No existe el fichero de diccionario: {path}"]

    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(raw, list) or not raw:
        return [], [f"{path.name} debe ser una lista YAML no vacía"]

    for i, entry in enumerate(raw, start=1):
        if not isinstance(entry, dict):
            errores.append(f"{path.name} entrada #{i}: no es un objeto YAML")
            continue
        eid = entry.get("id", f"#{i}")
        for campo in CAMPOS_OBLIGATORIOS:
            if campo not in entry:
                errores.append(f"{path.name} [{eid}]: falta el campo obligatorio '{campo}'")
            elif campo != "efectos" and (
                not isinstance(entry[campo], str) or not entry[campo].strip()
            ):
                errores.append(f"{path.name} [{eid}]: campo '{campo}' vacío o no es texto")

        if entry.get("capa") != capa_esperada:
            errores.append(
                f"{path.name} [{eid}]: capa='{entry.get('capa')}', esperada '{capa_esperada}'"
            )
        if entry.get("riesgo") not in RIESGOS_VALIDOS:
            errores.append(f"{path.name} [{eid}]: riesgo inválido '{entry.get('riesgo')}'")
        if entry.get("estado") not in ESTADOS_VALIDOS:
            errores.append(f"{path.name} [{eid}]: estado inválido '{entry.get('estado')}'")

        efectos = entry.get("efectos")
        if not isinstance(efectos, list):
            errores.append(f"{path.name} [{eid}]: 'efectos' debe ser una lista (puede ser [])")
        else:
            for ef in efectos:
                if ef not in EFECTOS_VALIDOS:
                    errores.append(f"{path.name} [{eid}]: efecto desconocido '{ef}'")
            if ("inseguro" in efectos or "borrado" in efectos or "procesos" in efectos) and entry.get("riesgo") != "rojo":
                errores.append(
                    f"{path.name} [{eid}]: efectos {efectos} exigen riesgo='rojo'"
                )
            if eid == "std.Unsafe" and entry.get("riesgo") != "rojo":
                errores.append(f"{path.name} [{eid}]: std.Unsafe debe tener riesgo='rojo'")

    return raw, errores


def validar_cobertura_ejemplos(ids_libreria: set[str]) -> list[str]:
    errores: list[str] = []
    ejemplos = sorted((REPO_ROOT / "ejemplos").rglob("*.blood"))
    if not ejemplos:
        return ["No se encontraron ficheros .blood en ejemplos/"]

    detectados: set[str] = set()
    for ej in ejemplos:
        out = subprocess.check_output([sys.executable, str(LECTOR_PATH), str(ej)])
        data = json.loads(out)
        for fn in data.get("funciones", []):
            for ef in fn.get("efectos", []):
                nombre = _normalizar_servicio(ef["nombre"])
                if nombre.startswith(PREFIJOS_LIBRERIA):
                    detectados.add(nombre)

    faltantes = sorted(detectados - ids_libreria)
    for f in faltantes:
        errores.append(
            f"Cobertura incompleta: el efecto/servicio '{f}' aparece en ejemplos/ pero falta en libreria.yaml"
        )
    return errores


def validar_todo() -> tuple[dict[str, int], list[str]]:
    nucleo, err_n = cargar_capa(NUCLEO_PATH, "nucleo")
    libreria, err_l = cargar_capa(LIBRERIA_PATH, "libreria")
    errores = err_n + err_l

    vistos: set[str] = set()
    for entry in nucleo + libreria:
        if isinstance(entry, dict) and isinstance(entry.get("id"), str):
            eid = entry["id"]
            if eid in vistos:
                errores.append(f"ID duplicado en diccionario: '{eid}'")
            vistos.add(eid)

    ids_libreria = {
        e["id"] for e in libreria if isinstance(e, dict) and isinstance(e.get("id"), str)
    }
    errores.extend(validar_cobertura_ejemplos(ids_libreria))

    resumen = {
        "nucleo": len(nucleo),
        "libreria": len(libreria),
        "total": len(nucleo) + len(libreria),
    }
    return resumen, errores


def main() -> int:
    resumen, errores = validar_todo()
    if errores:
        print("FALLO EN VALIDACIÓN DEL DICCIONARIO:", file=sys.stderr)
        for err in errores:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print(
        f"OK diccionario válido: {resumen['nucleo']} núcleo + {resumen['libreria']} librería "
        f"= {resumen['total']} entradas verificadas (cobertura 100% de ejemplos/)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
