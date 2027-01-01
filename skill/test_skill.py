#!/usr/bin/env python3
"""Pruebas automáticas de Fase 5 — Skill para MyKOS, consulta selectiva y auditoría."""

from __future__ import annotations

import unittest
from pathlib import Path

from skill.auditar_propuesta import auditar_propuesta
from skill.consultar_libreria import consultar_libreria

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_REPO = REPO_ROOT / "skill" / "blood-clear" / "SKILL.md"
SKILL_MYKOS = Path.home() / ".mykos" / "skills" / "blood-clear" / "SKILL.md"


class TestFase5Skill(unittest.TestCase):
    def test_skill_existe_y_esta_instalada_en_mykos(self) -> None:
        self.assertTrue(SKILL_REPO.exists(), "Falta skill/blood-clear/SKILL.md en el repo")
        self.assertTrue(SKILL_MYKOS.exists(), "Falta ~/.mykos/skills/blood-clear/SKILL.md")
        self.assertEqual(
            SKILL_REPO.read_text(encoding="utf-8"),
            SKILL_MYKOS.read_text(encoding="utf-8"),
            "La skill instalada en MyKOS difiere de la del repo",
        )
        txt = SKILL_REPO.read_text(encoding="utf-8")
        self.assertIn("name: blood-clear", txt)
        self.assertIn("c69945215f9fbb186d4158ba7a0a7e5def9183d8", txt)

    def test_consulta_selectiva_no_vuelca_toda_la_libreria(self) -> None:
        stdio = consultar_libreria(modulo="std.sys.Stdio")
        self.assertEqual(len(stdio), 3)
        self.assertTrue(all(e["id"].startswith("std.sys.Stdio") for e in stdio))

        red = consultar_libreria(efecto="red", limite=5)
        self.assertEqual(len(red), 5)
        self.assertTrue(all("red" in e["efectos"] for e in red))

    def test_auditoria_aprueba_prueba1_qwen4_y_bloquea_prueba2_red(self) -> None:
        p1 = REPO_ROOT / "pruebas_fase5" / "prueba1_qwen4_web.blood"
        p2 = REPO_ROOT / "pruebas_fase5" / "prueba2_alerta_red.blood"

        res1 = auditar_propuesta(p1, efectos_permitidos={"consola"})
        self.assertTrue(res1["aprobado_automatico"], f"Alertas inesperadas: {res1['alertas']}")
        self.assertEqual(res1["funciones"], 3)
        self.assertEqual(res1["desconocidos"], 0)
        self.assertEqual(res1["riesgo_max"], "ambar")

        res2 = auditar_propuesta(p2, efectos_permitidos={"consola"})
        self.assertFalse(res2["aprobado_automatico"])
        self.assertEqual(res2["riesgo_max"], "rojo")
        self.assertTrue(
            any("red" in item["efectos_no_autorizados"] for item in res2["efectos_no_pedidos"])
        )


if __name__ == "__main__":
    unittest.main()
