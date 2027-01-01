# Fase 1 — Lector: especificación de arranque

Objetivo: dado un fichero `.blood`, listar funciones, efectos declarados y llamadas, sin interpretarlo. Lo que no reconozca, marcado como desconocido.

## Entrada y salida
- Entrada: fichero `.blood` + commit de Blood contra el que se lee (`blood-lock.json`).
- Salida: JSON estructurado y determinista (objeto raíz):
  ```json
  {
    "fichero": "ejemplos/c-host/package.blood",
    "blood_commit": "c69945215f9fbb186d4158ba7a0a7e5def9183d8",
    "servicios_externos": [],
    "funciones": [],
    "desconocidos": []
  }
  ```
- Cada entrada en `funciones` incluye:
  - `nombre`, `namespace`, `linea_inicio`, `linea_fin`
  - `parametros`: lista de `{ "nombre": "...", "tipo": "..." }` tal cual
  - `devuelve`: tipo tal cual, o `null`
  - `efectos`: lista de servicios/efectos declarados (`needs`/`fails`/`provides`, `extern service`)
  - `llama_a`: funciones llamadas dentro del cuerpo
  - `desconocidos`: construcciones no reconocidas dentro de la función, con línea. Nunca se rellenan.
- Cualquier construcción o nodo `ERROR` fuera de una función queda registrado en `desconocidos` a nivel raíz, con su línea.

## Cómo se parsea
- Gramática oficial tree-sitter de `editors/tree-sitter/` en `anomalyco/blood`, fijada al mismo commit que `blood-lock.json` (`c69945215f9fbb186d4158ba7a0a7e5def9183d8`).
- `blood lsp` solo como comprobación cruzada de tipos/efectos cuando el compilador esté instalado; el lector no depende de él.
- Nada de regex para estructura. Regex solo para texto dentro de nodos ya parseados, si hace falta.

## Orden de ataque
1. `ejemplos/c-host/package.blood` (4 líneas): sin funciones; el lector debe devolver `"funciones": []` y no inventar ninguna.
2. `ejemplos/c-library/main.blood` (40 líneas): `extern service Stats` con `mean` y `each`, tipos y callbacks.
3. `ejemplos/c-host/words.blood` (74 líneas): servicio externo y funciones propias.
4. `ejemplos/llm-gateway/src/main.blood` (763 líneas): efectos reales de red e I/O; aquí se ve si el lector aguanta.

## Hecho cuando
- Los cuatro ejemplos salen listados sin fallar.
- Cada función lleva sus efectos declarados tal cual están en el código.
- Todo lo no reconocido aparece en `desconocidos` con su línea, sin excepciones silenciosas.
- La salida es JSON válido y estable: mismo fichero, misma salida, byte a byte.
