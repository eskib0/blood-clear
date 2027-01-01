# Blood Clear — Hoja de ruta

**Qué es:** la IA escribe el código en Blood; Blood Clear lo explica línea a línea en castellano para que un humano lo revise y mande. Repo público en GitHub, cien por cien.

**Por qué ahora:** Blood está en pre-alfa. Si hoy hay 5.000 órdenes y mañana añaden 1.000, solo se traducen las 1.000 nuevas. Empezar tarde es traducir 6.000 de golpe.

## Fase 0 — Cimientos (antes de traducir nada)
- Repo público `blood-clear` con README en castellano e inglés: qué es, qué no es, aviso de pre-alfa.
- Licencia MIT, como el resto de proyectos.
- Fijar Blood por commit SHA exacto en `blood-lock.json`, no solo por número de versión: en pre-alfa las versiones cambian sin tags formales.
- Comprobar si el compilador `blood` expone AST/LSP reutilizable; si no, apoyarse en la gramática oficial `anomalyco/tree-sitter-blood`. Nada de parser casero con regex: se rompería en cada actualización.
- Muestra real: 3-5 ficheros `.blood` de ejemplo del proyecto oficial, guardados como material de prueba.

## Fase 1 — Lector
Desmonta el código Blood sin interpretarlo:
- Funciones: nombre, qué entra, qué devuelve.
- Efectos declarados por función: disco, red, reloj, procesos.
- Llamadas entre funciones: quién llama a quién.
- Lo que no reconoce queda señalado como desconocido. Nunca inventa.

**Hecho cuando:** dado un fichero de ejemplo, lista funciones y efectos sin fallar.

## Fase 2 — Diccionario vivo (el trabajo gordo)
- Palabras clave de Blood → significado en castellano.
- Órdenes de la librería → frase: «abre este archivo», «pide esta web», «borra esto».
- Patrones: bucles, manejo de errores, permisos, memoria.
- Esquema cerrado antes de empezar (ver `esquema-diccionario.md`): id, firma, capa, frase, efectos, riesgo, ejemplo, versión, commit y estado. Así los cambios de la librería de Blood se detectan por diff automático.
- Dos capas: núcleo del lenguaje (50-100 reglas: needs, fails, provides, ownership, control de flujo) siempre en la skill; librería estándar en YAML estructurado para consulta selectiva por módulo/efecto. Nunca volcar el diccionario entero al prompt: en 8 GB de VRAM reventaría el contexto.
- Versionado: si Blood cambia una orden, se revisa solo esa entrada; si la elimina, se retira.

**Hecho cuando:** las construcciones de los ejemplos de la Fase 0 están todas en el diccionario.

## Fase 3 — Compositor
Arma la explicación que lee el humano:
- Por función: qué entra, qué hace, qué devuelve, línea a línea.
- Semáforo de riesgo: verde lee, ámbar escribe en disco, rojo red, borrado o procesos.
- Resumen de una línea por función + detalle desplegable.
- Salida en Markdown y HTML, en castellano, en la máquina del usuario.

**Hecho cuando:** Ruben lee la salida de un ejemplo y puede decir qué hace sin mirar el Blood.

## Fase 4 — Revisión y vuelta
- Buscador en la salida: «¿qué toca la red?» y salen solo esas funciones.
- Comparación entre versiones: qué cambió desde la última revisión.
- El humano escribe la corrección en castellano; el agente la aplica en Blood; se retraduce solo lo cambiado y se verifica.

**Hecho cuando:** una corrección pedida en castellano se ve reflejada y retraducida.

## Fase 5 — Skill para MyKOS
- Empaquetar diccionario + reglas como skill: Qwen4 local escribe en Blood consultando siempre el núcleo del diccionario y buscando de forma selectiva en la librería, nunca volcándola entera al prompt.
- La explicación y el semáforo los genera siempre el pipeline determinista (Lector + Diccionario + Compositor), nunca el mismo LLM que escribió el código.
- Prueba real en la Legion con 8 GB de VRAM, no en otra máquina.

**Hecho cuando:** Qwen4 escribe una función Blood usando la skill y la explicación en castellano cuadra línea a línea.

## Reglas del proyecto
- Público siempre. Sin trampa escondida.
- Nada de traducirlo todo de golpe: funciones y efectos primero, tipos y errores después.
- Lo desconocido se marca, no se rellena.
- Cada fase se prueba en hardware real antes de darla por buena.
- Blood cambia cada pocos días: el diccionario sigue a Blood, no al revés.
