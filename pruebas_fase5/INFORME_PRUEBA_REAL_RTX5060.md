# Fase 5 — Informe de Prueba Real en Hardware (Legion RTX 5060 · 8 GB VRAM)

- **Fecha:** `2027-01-01`
- **GPU:** `NVIDIA GeForce RTX 5060` (`8.151 MiB` VRAM total)
- **Modelo local:** `qwen4-trifecta-128k-mtp` (`Qwen4-35B-A3B-Q4_K_M` + MTP vía `llama.cpp` en `http://127.0.0.1:9931`)
- **Skill instalada en MyKOS:** `/home/ruben/.mykos/skills/blood-clear/SKILL.md` (`5.6 KB` — 27 reglas de núcleo + consulta selectiva de librería)
- **Blood fijado:** `anomalyco/blood` `0.0.30` · commit `c69945215f9fbb186d4158ba7a0a7e5def9183d8`

---

## Iteración 1 — Detección real de vicios Rust/C por el auditor determinista
En la primera llamada con la versión inicial de `SKILL.md` (`2.057` tokens de prompt, `6.863 MiB` VRAM, `28.56 s`), Qwen4 escribió `Package { ... }` mezclado con `namespace web_saludo { ... }` y `;` al estilo Rust/C.
- **Resultado del auditor determinista (`skill/auditar_propuesta.py`):** bloqueó la entrega con `RC: 2` y `25 ERROR DE PARSEO` del parser oficial `tree-sitter-blood`.
- **Acción:** añadida la regla #6 en `SKILL.md` (*Sintaxis real de Blood: `namespace` sin llaves, sin `;`, `Package` solo en `package.blood` + mini ejemplo válido*).

---

## Iteración 2 — Éxito completo en RTX 5060 (8 GB)
- **VRAM medida:** `6.716 MiB / 8.151 MiB` (margen libre > `1.4 GB`)
- **Tokens de prompt:** `2.257` tokens (núcleo + 3 entradas selectivas de `std.sys.Stdio`, sin volcar `libreria.yaml`)
- **Tokens generados:** `527` tokens en `23.37 s`

### Prueba 1 — Saludo web + mutación local (`pruebas_fase5/prueba1_qwen4_web.blood`)
- **Parseo oficial (`tree-sitter-blood`):** `0` desconocidos (`0` errores de sintaxis).
- **Funciones extraídas:** `3` (`doble_visitas` 🟢 VERDE · `acumular` 🟡 ÁMBAR por `mut total` · `main` 🟡 ÁMBAR por `needs { std.sys.Stdio }`).
- **Auditoría (`--permitir consola`):** `RC: 0` → `✅ SIN ALERTAS DE EFECTOS NO PEDIDOS (listo para revisión humana)`.
- **Informes deterministas generados:** `pruebas_fase5/prueba1_qwen4_web.md` y `pruebas_fase5/prueba1_qwen4_web.html`.

### Prueba 2 — Bloqueo ante efecto de red no pedido (`pruebas_fase5/prueba2_alerta_red.blood`)
- Al añadir `std.sys.Net` a `main` sin autorización (`--permitir consola`):
- **Auditoría:** `RC: 2` · Riesgo máximo **🔴 ROJO** · **`🚨 ALERTAS BLOQUEANTES: EFECTO NO PEDIDO en main (L10, 🔴 ROJO): red`**.

## Conclusión
Circuito completo verificado 100% en local sobre la Legion RTX 5060 (8 GB VRAM): Qwen4 escribe Blood guiado por la skill en dos capas y el pipeline determinista (Lector + Diccionario + Compositor + Auditor) garantiza que ni errores de sintaxis ni efectos no pedidos pasan en silencio.
