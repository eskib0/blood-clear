# Blood Clear — Sangre Clara

La IA escribe el código en [Blood](https://github.com/anomalyco/blood). Blood Clear lo explica línea a línea en castellano para que un humano lo revise y mande.

> **Aviso:** Blood está en pre-alfa y cambia cada pocos días. Este proyecto sigue a Blood, no al revés. Cada traducción indica contra qué versión de Blood vale.

## Qué es
- Un lector que desmonta código Blood: funciones, efectos declarados (disco, red, reloj, procesos) y llamadas entre funciones.
- Un diccionario vivo: cada orden de Blood, su frase en castellano, un ejemplo corto y la versión en la que apareció.
- Un compositor que arma la explicación en Markdown/HTML con semáforo de riesgo: verde lee, ámbar escribe, rojo red, borrado o procesos.
- Una skill para MyKOS: el modelo local consulta siempre el núcleo del diccionario y la librería de forma selectiva antes de escribir Blood. La explicación la genera siempre el pipeline determinista, nunca el mismo modelo que escribió el código.

## Qué no es
- No traduce tu código a Blood. Eso ya existe.
- No esconde nada: lo desconocido se marca como desconocido, nunca se rellena.
- No sustituye tu revisión. La hace posible.

## Estado
Fases 0–5 completadas y verificadas en local (RTX 5060 · 8 GB VRAM, 22/22 tests OK). Hoja de ruta en `hoja-de-ruta.md` e informe de prueba real en `pruebas_fase5/INFORME_PRUEBA_REAL_RTX5060.md`.

## Licencia
MIT.

## English

The AI writes the code in [Blood](https://github.com/anomalyco/blood). Blood Clear explains it line by line in Castilian Spanish so a human can review it and stay in charge. Blood is pre-alpha; every translation states the exact Blood commit it was validated against (`blood-lock.json`).
