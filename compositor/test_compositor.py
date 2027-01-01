#!/usr/bin/env python3
"""Pruebas automáticas del Compositor determinista (Fase 3)."""

from __future__ import annotations

import unittest
from pathlib import Path

from compositor.blood_compositor import componer_fichero

REPO_ROOT = Path(__file__).resolve().parent.parent


class TestBloodCompositor(unittest.TestCase):
    def test_determinismo_byte_a_byte_md_y_html(self) -> None:
        ejemplos = [
            "ejemplos/c-host/package.blood",
            "ejemplos/c-library/main.blood",
            "ejemplos/c-host/words.blood",
            "ejemplos/llm-gateway/src/main.blood",
        ]
        for rel in ejemplos:
            p = REPO_ROOT / rel
            md1, html1, _ = componer_fichero(p)
            md2, html2, _ = componer_fichero(p)
            self.assertEqual(md1.encode("utf-8"), md2.encode("utf-8"), f"MD no determinista en {rel}")
            self.assertEqual(html1.encode("utf-8"), html2.encode("utf-8"), f"HTML no determinista en {rel}")
            self.assertTrue(html1.startswith("<!DOCTYPE html>"))
            self.assertTrue(html1.rstrip().endswith("</html>"))

    def test_package_sin_funciones_ni_huecos(self) -> None:
        md, html_doc, comp = componer_fichero(REPO_ROOT / "ejemplos/c-host/package.blood")
        self.assertEqual(comp["funciones"], [])
        self.assertEqual(comp["riesgo_max"], "verde")
        self.assertIn("Sin funciones declaradas", md)
        self.assertIn("sin huecos", md)
        self.assertIn("sin huecos", html_doc)

    def test_c_library_semaforo_y_servicios(self) -> None:
        md, _, comp = componer_fichero(REPO_ROOT / "ejemplos/c-library/main.blood")
        riesgos = {f["nombre"]: f["riesgo"] for f in comp["funciones"]}
        self.assertEqual(riesgos["count_above"], "ambar")
        self.assertEqual(riesgos["above_mean"], "rojo")
        self.assertEqual(riesgos["main"], "rojo")
        self.assertIn("extern service Stats", md)

    def test_words_std_unsafe_siempre_rojo(self) -> None:
        md, html_doc, comp = componer_fichero(REPO_ROOT / "ejemplos/c-host/words.blood")
        riesgos = {f["nombre"]: f["riesgo"] for f in comp["funciones"]}
        self.assertEqual(riesgos["split_words"], "verde")
        self.assertEqual(riesgos["tidy"], "ambar")
        self.assertEqual(riesgos["each"], "rojo")
        self.assertIn("provides:std.Unsafe", md)
        self.assertIn("badge-rojo", html_doc)

    def test_llm_gateway_37_funciones_y_red_rojo(self) -> None:
        md, html_doc, comp = componer_fichero(REPO_ROOT / "ejemplos/llm-gateway/src/main.blood")
        self.assertEqual(len(comp["funciones"]), 37)
        self.assertEqual(comp["riesgo_max"], "rojo")
        self.assertIn("needs:std.sys.Net", md)
        self.assertIn("<details", html_doc)
        # Las 37 funciones en HTML empiezan plegadas para no abrumar
        self.assertNotIn('" open>', html_doc)


if __name__ == "__main__":
    unittest.main()
