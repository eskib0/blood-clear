#!/usr/bin/env python3
"""Pruebas automáticas de Fase 4 — Revisión y vuelta (buscador, diff y vuelta)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from revision.blood_buscador import buscar_fichero
from revision.blood_diff import comparar_ficheros
from revision.blood_vuelta import verificar_vuelta

REPO_ROOT = Path(__file__).resolve().parent.parent


class TestFase4Revision(unittest.TestCase):
    def test_buscador_red_llm_gateway_sin_falsos_positivos(self) -> None:
        p = REPO_ROOT / "ejemplos/llm-gateway/src/main.blood"
        res1, txt1 = buscar_fichero(p, pregunta="¿qué toca la red?")
        res2, txt2 = buscar_fichero(p, pregunta="¿qué toca la red?")
        self.assertEqual(txt1.encode("utf-8"), txt2.encode("utf-8"))
        self.assertGreater(len(res1), 0)
        for item in res1:
            self.assertIn("red", item["efectos_tags"])
            self.assertEqual(item["riesgo"], "rojo")

    def test_buscador_sin_resultados_dice_ninguna(self) -> None:
        _, txt_pkg = buscar_fichero(
            REPO_ROOT / "ejemplos/c-host/package.blood",
            pregunta="¿qué toca la red?",
        )
        self.assertEqual(txt_pkg.strip(), "ninguna")

        _, txt_disk = buscar_fichero(
            REPO_ROOT / "ejemplos/c-host/words.blood",
            pregunta="¿qué escribe en disco?",
        )
        self.assertEqual(txt_disk.strip(), "ninguna")

    def test_buscador_rojo_y_quien_llama_en_words(self) -> None:
        p = REPO_ROOT / "ejemplos/c-host/words.blood"
        res_rojo, _ = buscar_fichero(p, pregunta="¿qué es rojo?")
        self.assertEqual([r["nombre"] for r in res_rojo], ["each"])

        res_callers, _ = buscar_fichero(p, pregunta="¿quién llama a split_words?")
        self.assertEqual(
            [r["nombre"] for r in res_callers],
            ["count", "average", "tidy", "each"],
        )

    def test_diff_detecta_subida_verde_a_rojo_primero(self) -> None:
        orig = REPO_ROOT / "ejemplos/c-host/words.blood"
        codigo = orig.read_text(encoding="utf-8")
        # Inyectar a propósito `needs { std.sys.Net }` en la función verde `count`
        modificado = codigo.replace(
            "pub fn count(text: [u8]) -> u64 {",
            "pub fn count(text: [u8]) -> u64 needs { std.sys.Net } {",
            1,
        )
        self.assertNotEqual(codigo, modificado)

        with tempfile.NamedTemporaryFile(suffix=".blood", mode="w", delete=False) as tf:
            tf.write(modificado)
            tmp = Path(tf.name)
        try:
            diff1, md1 = comparar_ficheros(orig, tmp)
            _, md2 = comparar_ficheros(orig, tmp)
            self.assertEqual(md1.encode("utf-8"), md2.encode("utf-8"))
            self.assertTrue(diff1["requiere_aprobacion"])
            self.assertGreater(len(diff1["alertas"]), 0)
            self.assertEqual(diff1["alertas"][0]["clave"], "words.count")
            # La sección de alertas tiene que ir ANTES que el resumen de cambios
            self.assertLess(md1.index("## 🚨 ALERTAS"), md1.index("## Resumen de cambios"))
            self.assertIn("REQUIERE APROBACIÓN HUMANA", md1)
            self.assertIn("🟢 VERDE → 🔴 ROJO", md1)
        finally:
            tmp.unlink(missing_ok=True)

    def test_vuelta_completa_correccion_en_castellano(self) -> None:
        orig = REPO_ROOT / "ejemplos/c-library/main.blood"
        codigo = orig.read_text(encoding="utf-8")
        # Corrección en castellano: añadir función pura `doble(x: f64) -> f64`
        modificado = codigo + "\nfn doble(x: f64) -> f64 {\n    x + x\n}\n"

        with tempfile.NamedTemporaryFile(suffix=".blood", mode="w", delete=False) as tf:
            tf.write(modificado)
            tmp = Path(tf.name)
        try:
            res1, inf1 = verificar_vuelta(
                orig,
                tmp,
                correccion_es="Añadir una función auxiliar pura llamada doble que multiplique x por dos.",
                objetivo="stats.doble",
            )
            _, inf2 = verificar_vuelta(
                orig,
                tmp,
                correccion_es="Añadir una función auxiliar pura llamada doble que multiplique x por dos.",
                objetivo="stats.doble",
            )
            self.assertEqual(inf1.encode("utf-8"), inf2.encode("utf-8"))
            self.assertFalse(res1["aprobacion_requerida"])
            self.assertEqual([f["nombre"] for f in res1["diff"]["anadidas"]], ["doble"])
            self.assertEqual(res1["diff"]["anadidas"][0]["riesgo"], "verde")
            self.assertIn("RETRADUCCIÓN VERIFICADA SIN SUBIDA DE RIESGO", inf1)
            self.assertIn("`doble`", res1["md_despues"])
        finally:
            tmp.unlink(missing_ok=True)

    def test_html_contiene_filtros_de_semaforo_y_efecto(self) -> None:
        html_path = REPO_ROOT / "salidas/llm-gateway-src-main.html"
        html_txt = html_path.read_text(encoding="utf-8")
        self.assertIn('id="barra-filtros"', html_txt)
        self.assertIn('id="filtro-efecto"', html_txt)
        self.assertIn('data-riesgo="rojo"', html_txt)
        self.assertIn('data-efectos="', html_txt)


if __name__ == "__main__":
    unittest.main()
