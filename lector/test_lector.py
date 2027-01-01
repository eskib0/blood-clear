#!/usr/bin/env python3
"""Pruebas automáticas del Lector de Fase 1 contra los 4 ejemplos oficiales."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
LECTOR = REPO_ROOT / "lector" / "blood_lector.py"


class TestBloodLector(unittest.TestCase):
    def _run(self, path: Path) -> tuple[bytes, dict]:
        out1 = subprocess.check_output([sys.executable, str(LECTOR), str(path)])
        out2 = subprocess.check_output([sys.executable, str(LECTOR), str(path)])
        self.assertEqual(out1, out2, f"La salida no es determinista byte a byte en {path}")
        return out1, json.loads(out1)

    def test_package_sin_funciones(self) -> None:
        _, data = self._run(REPO_ROOT / "ejemplos/c-host/package.blood")
        self.assertEqual(data["funciones"], [])
        self.assertEqual(data["servicios_externos"], [])
        self.assertEqual(data["desconocidos"], [])

    def test_c_library_main(self) -> None:
        _, data = self._run(REPO_ROOT / "ejemplos/c-library/main.blood")
        self.assertEqual(data["namespace"], "stats")
        self.assertEqual(len(data["servicios_externos"]), 1)
        self.assertEqual(data["servicios_externos"][0]["nombre"], "Stats")
        self.assertEqual(
            [m["nombre"] for m in data["servicios_externos"][0]["metodos"]],
            ["mean", "each"],
        )
        self.assertEqual(
            [f["nombre"] for f in data["funciones"]],
            ["count_above", "above_mean", "main"],
        )
        main_fn = data["funciones"][2]
        self.assertIn({"clase": "needs", "nombre": "std.sys.Stdio"}, main_fn["efectos"])
        self.assertIn({"clase": "fails", "nombre": "std.sys.IoError"}, main_fn["efectos"])
        self.assertIn({"clase": "provides", "nombre": "Stats"}, main_fn["efectos"])
        self.assertEqual(data["desconocidos"], [])

    def test_c_host_words(self) -> None:
        _, data = self._run(REPO_ROOT / "ejemplos/c-host/words.blood")
        self.assertEqual(data["namespace"], "words")
        self.assertEqual(len(data["servicios_externos"]), 1)
        self.assertEqual(data["servicios_externos"][0]["nombre"], "Visitor")
        self.assertEqual(data["servicios_externos"][0]["visibilidad"], "priv")
        self.assertEqual(
            [f["nombre"] for f in data["funciones"]],
            ["split_words", "count", "average", "tidy", "each"],
        )
        each_fn = data["funciones"][4]
        self.assertIn({"clase": "provides", "nombre": "std.Unsafe"}, each_fn["efectos"])
        self.assertIn({"clase": "provides", "nombre": "Visitor"}, each_fn["efectos"])
        self.assertEqual(data["desconocidos"], [])

    def test_llm_gateway_main(self) -> None:
        _, data = self._run(REPO_ROOT / "ejemplos/llm-gateway/src/main.blood")
        self.assertEqual(len(data["funciones"]), 37)
        efectos = {
            (e["clase"], e["nombre"])
            for f in data["funciones"]
            for e in f["efectos"]
        }
        self.assertIn(("needs", "std.sys.Net"), efectos)
        self.assertIn(("needs", "std.sys.Clock"), efectos)
        self.assertIn(("needs", "http.client.HostLookup"), efectos)
        self.assertEqual(data["desconocidos"], [])

    def test_codigo_roto_reporta_desconocidos(self) -> None:
        with tempfile.NamedTemporaryFile(suffix=".blood", mode="w", delete=False) as tf:
            tf.write("namespace roto\nfn mala(x: i32) {\n  @@@ esto_no_existe\n}\n")
            tmp_path = Path(tf.name)
        try:
            _, data = self._run(tmp_path)
            unk = data["desconocidos"] + [
                u for f in data["funciones"] for u in f["desconocidos"]
            ]
            self.assertGreater(len(unk), 0)
            self.assertTrue(any(u["linea"] == 3 for u in unk))
        finally:
            tmp_path.unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()
