# Fase 3 — Compositor: especificación de arranque

Objetivo: convertir la salida del lector + el diccionario en la explicación que lee el humano, en castellano, con semáforo de riesgo. Determinista de principio a fin: mismo código, misma explicación, byte a byte. Ningún LLM redacta aquí.

## Entrada y salida
- Entrada: JSON del lector (Fase 1) + `diccionario/nucleo.yaml` y `diccionario/libreria.yaml` (Fase 2).
- Salida: Markdown y HTML en castellano, en la máquina del usuario. Sin red, sin nube.

## Qué lleva la explicación
- Cabecera: fichero, namespace, commit de Blood contra el que se leyó.
- Resumen del fichero en una línea: cuántas funciones, qué efectos toca, riesgo máximo.
- Por función:
  - Semáforo: verde lee/calcula, ámbar escribe, rojo red/borrado/procesos/inseguro. El riesgo de la función es el mayor de sus efectos y de las funciones a las que llama.
  - Qué entra (parámetros con tipo), qué devuelve.
  - Efectos declarados, cada uno con su frase del diccionario.
  - A quién llama, con enlace a esa función dentro del documento.
  - Línea a línea: cada línea de código con su frase en castellano al lado. Si una construcción no está en el diccionario, se marca «sin traducir» con su línea. Nunca se rellena.
- Cierre: lista de desconocidos y de líneas sin traducir, si las hay. Si no hay, se dice: «sin huecos».

## Reglas
- Toda frase sale del diccionario. Si no está en el diccionario, no se escribe: se marca.
- El semáforo se calcula de los efectos declarados, no se opina.
- HTML a mano, sin frameworks, tema oscuro, como MyKOS. Markdown primero; el HTML es la misma explicación con color.
- Salida estable: mismo fichero y mismo diccionario, misma salida byte a byte, para poder comparar versiones en Fase 4.

## Orden de ataque
1. `ejemplos/c-host/package.blood`: explicación mínima, sin funciones, sin inventar nada.
2. `ejemplos/c-library/main.blood`: servicios externos y semáforo.
3. `ejemplos/c-host/words.blood`: `provides:std.Unsafe` tiene que salir en rojo sí o sí.
4. `ejemplos/llm-gateway/src/main.blood`: 37 funciones, red de verdad; aquí se ve si la explicación se lee o abruma.

## Hecho cuando
- Los cuatro ejemplos salen explicados en Markdown y HTML sin fallar.
- Ruben lee la explicación del llm-gateway y puede decir qué hace cada función sin mirar el Blood.
- Ninguna frase que no salga del diccionario; huecos marcados, no rellenados.
- Determinismo byte a byte comprobado por test.
