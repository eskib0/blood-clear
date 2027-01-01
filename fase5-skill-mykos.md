# Fase 5 — Skill para MyKOS: especificación de arranque

Objetivo: que tu Qwen4 local escriba Blood consultando el diccionario, y que todo lo que escriba pase por el pipeline determinista antes de que tú lo apruebes. La IA escribe; Blood Clear audita; tú mandas.

## Qué lleva la skill
- `SKILL.md` en el formato de skills locales de MyKOS (`~/.mykos/skills/blood-clear/SKILL.md`), para que el descubrimiento dinámico la encuentre en caliente.
- El núcleo del diccionario (27 entradas) siempre dentro: es lo que el modelo consulta antes de escribir cada construcción.
- La librería NO va entera en el prompt: búsqueda selectiva por módulo/efecto sobre `libreria.yaml` con una herramienta de consulta. En 8 GB de VRAM, volcarla entera reventaría el contexto.
- Reglas duras en la skill:
  - Solo construcciones que estén en el diccionario. Si no está, no se inventa: se pide o se marca.
  - Efectos declarados siempre (`needs`/`fails`/`provides`), sin esconder ninguno.
  - Nada de `std.Unsafe` ni red sin que tú lo hayas pedido expresamente.

## El circuito completo
1. Tú pides en castellano qué quieres.
2. Qwen4 escribe el código Blood consultando núcleo + búsqueda en librería.
3. El pipeline determinista (lector + diccionario + compositor) explica lo escrito en castellano, con semáforo.
4. Si hay huecos sin traducir o efectos no pedidos, se marca y vuelve al modelo o a ti, nunca se da por bueno en silencio.
5. Tú apruebas, corriges en castellano (Fase 4) o lo echas atrás.

## Prueba real, en tu máquina
- En la Legion con 8 GB de VRAM, no en otra: Qwen4 35B-A3B vía llama.cpp, como siempre.
- Primera prueba visual y rápida, como dijiste: un programita web pequeño en Blood (compila a WebAssembly, blood-web existe), pedido en castellano, explicado por Blood Clear y revisado por ti sin leer Blood.
- Segunda prueba: una función que toque disco, para ver el ámbar; y comprobar que si el modelo intenta red sin pedirla, la alerta salta.

## Hecho cuando
- La skill se descubre en MyKOS y Qwen4 la usa sin que le pegues el diccionario a mano.
- El programa web de prueba se escribe, se explica en castellano línea a línea y cuadra con lo pedido.
- Ningún efecto no pedido pasa sin alerta.
- Todo el circuito corre en local, en tu máquina, con tus reglas.
