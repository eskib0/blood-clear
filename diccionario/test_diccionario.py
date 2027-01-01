#!/usr/bin/env python3
"""Pruebas automáticas del Diccionario vivo (Fase 2)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from diccionario.validar_diccionario import cargar_capa, validar_todo


class TestDiccionario(unittest.TestCase):
    def test_diccionario_completo_valido_y_cobertura_100(self) -> None:
        resumen, errores = validar_todo()
        self.assertEqual(errores, [], f"Errores encontrados: {errores}")
        self.assertGreaterEqual(resumen["nucleo"], 20)
        self.assertGreaterEqual(resumen["libreria"], 40)

    def test_validador_falla_si_falta_campo(self) -> None:
        with tempfile.NamedTemporaryFile(suffix=".yaml", mode="w", delete=False) as tf:
            tf.write("- id: test.incompleta\n  blood: 'test()'\n  capa: libreria\n")
            tmp = Path(tf.name)
        try:
            _, errores = cargar_capa(tmp, "libreria")
            self.assertGreater(len(errores), 0)
            self.assertTrue(any("frase" in e for e in errores))
        finally:
            tmp.unlink(missing_ok=True)

    def test_validador_exige_rojo_en_std_unsafe(self) -> None:
        with tempfile.NamedTemporaryFile(suffix=".yaml", mode="w", delete=False) as tf:
            tf.write(
                "- id: std.Unsafe\n"
                "  blood: 'provide { std.Unsafe }'\n"
                "  capa: libreria\n"
                "  frase: 'Prueba'\n"
                "  efectos: [inseguro]\n"
                "  riesgo: verde\n"
                "  ejemplo: 'provide { std.Unsafe } {}'\n"
                "  desde: '0.0.30'\n"
                "  commit: 'c6994521'\n"
                "  estado: vigente\n"
            )
            tmp = Path(tf.name)
        try:
            _, errores = cargar_capa(tmp, "libreria")
            self.assertTrue(any("rojo" in e for e in errores))
        finally:
            tmp.unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()
