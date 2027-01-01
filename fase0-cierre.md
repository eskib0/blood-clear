# Fase 0 — Cierre y material de prueba

Comprobado el 2027-01-01 contra `anomalyco/blood` rama `dev`, commit `c69945215f9fbb186d4158ba7a0a7e5def9183d8` (Blood 0.0.30), el mismo fijado en `blood-lock.json`.

## Parser: hay camino oficial, nada de regex
- El compilador trae servidor de lenguaje: `blood lsp` (documentado en `editors/nvim/README.md` del repo oficial).
- La gramática tree-sitter vive dentro del repo oficial en `editors/tree-sitter/`, además del espejo `anomalyco/tree-sitter-blood`.
- Decisión para Fase 1: lector apoyado en tree-sitter oficial; `blood lsp` como fuente de comprobación de tipos y efectos. Si el AST del compilador se expone algún día, se migra.

## Material de prueba (ejemplos oficiales)
Carpeta `examples/` del repo oficial, 24 ficheros `.blood`. Para empezar, estos cuatro, de menor a mayor:

1. `examples/c-host/package.blood` (4 líneas) — mínimo: declaración de paquete.
2. `examples/c-library/main.blood` (40 líneas) — llamadas a C y vuelta, tipos y callbacks.
3. `examples/c-host/words.blood` (74 líneas) — librería pequeña con servicio externo (`extern service`).
4. `examples/llm-gateway/src/main.blood` (763 líneas) — aplicación real con efectos de red/I/O para probar el semáforo de riesgo.

Guardados tal cual en `ejemplos/` del repo, con su origen, commit y SHA-256 anotados en `ejemplos/ORIGEN.md`. No se modifican: son el patrón contra el que se prueba el lector.

## Hecho cuando
- [x] Repo público creado con README, hoja de ruta, `blood-lock.json` y esquema.
- [x] Versión de Blood fijada por SHA (`c69945215f9fbb186d4158ba7a0a7e5def9183d8`).
- [x] Camino de parser decidido con fuente oficial (`editors/tree-sitter/` + `blood lsp`).
- [x] Ejemplos copiados a `ejemplos/` sin modificar.

**Fase 0 cerrada.** Siguiente paso: **Fase 1 (Lector)** — listar funciones, efectos declarados y llamadas de estos ejemplos sin fallar.
