# Fase 2 — Diccionario vivo: especificación de arranque

Objetivo: cada construcción de Blood que aparece en los ejemplos, con su frase en castellano. Sin frase verificada, la entrada no existe: lo desconocido se marca, no se rellena.

## Dos capas, siempre
- **Núcleo** (`diccionario/nucleo.yaml`): 50-100 reglas del lenguaje — `needs`, `fails`, `provides`, `extern service`, `layer`, `namespace`, `priv`, ownership, control de flujo, `@derive`. Va siempre en la skill.
- **Librería** (`diccionario/libreria.yaml`): órdenes de la stdlib por módulo. Se consulta de forma selectiva por módulo/efecto, nunca se vuelca entera al prompt: en 8 GB de VRAM reventaría el contexto.

## Formato
El de `esquema-diccionario.md`, sin cambios: `id`, `blood`, `capa`, `frase`, `efectos`, `riesgo`, `ejemplo`, `desde`, `commit`, `estado`. `efectos: []` = función pura.

## De dónde salen las entradas
1. Primero, lo que el lector ya ve en los cuatro ejemplos: los 26 efectos reales del llm-gateway y los servicios de words/c-library mandan. Si aparece en un ejemplo, tiene entrada.
2. Después, el núcleo del lenguaje según la guía oficial de Blood en el commit fijado (`c6994521`).
3. Nada de traducir la stdlib entera de golpe: crece por módulos según se usen.

## Riesgo, con criterio fijo
- **Verde:** solo lee o calcula. Sin efectos o solo lectura.
- **Ámbar:** escribe en disco o cambia estado local.
- **Rojo:** red, borrado, procesos o código inseguro (`provides:std.Unsafe` es rojo siempre).

## Versionado
- Cada entrada lleva `commit` contra el que se validó.
- Al actualizar `blood-lock.json`, se revisan solo las entradas cuyo módulo cambió; las demás ni se tocan.
- Orden eliminada en Blood → `estado: retirada`, no se borra la entrada: el historial manda.

## Hecho cuando
- Todo efecto y servicio que el lector detecta en los cuatro ejemplos tiene entrada con frase en castellano.
- El núcleo cubre las construcciones de los ejemplos sin huecos.
- Un validador comprueba el YAML contra el esquema y falla si falta un campo.
- Ninguna entrada sin ejemplo real o de la guía oficial.
