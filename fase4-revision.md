# Fase 4 — Revisión y vuelta: especificación de arranque

Objetivo: que revisar sea rápido y que tu corrección en castellano vuelva al código sin perder el control. Determinista en la revisión; el agente aplica, el pipeline verifica.

## 1. Buscador en la explicación
- Preguntas directas sobre la salida del lector, sin LLM: «¿qué toca la red?», «¿qué escribe en disco?», «¿qué es rojo?», «¿quién llama a esta función?».
- Respuesta: solo las funciones que cumplen, con su semáforo y su frase. Si ninguna cumple, se dice: «ninguna».
- En el HTML, filtros por semáforo y por efecto, a mano y sin frameworks. En terminal, el mismo buscador por comandos.

## 2. Comparación entre versiones
- Dos salidas del lector del mismo fichero, antes y después: qué funciones aparecieron, desaparecieron o cambiaron.
- Cambios de efectos destacados aparte: si una función pasa de verde a rojo, eso va primero y en grande. Un efecto nuevo de red o borrado nunca pasa desapercibido.
- Determinista: misma pareja de versiones, mismo informe byte a byte.

## 3. La vuelta: tu corrección manda
- Escribes la corrección en castellano, pegada a la función o línea que revisas.
- El agente la aplica en Blood. Solo eso, sin tocar lo demás.
- Se vuelve a pasar lector + compositor sobre lo cambiado y se te enseña la comparación: antes y después, en castellano.
- Si el cambio introduce un efecto nuevo o sube el semáforo, se marca antes de darlo por bueno. Tú apruebas o lo echas atrás.
- Nada se da por corregido sin retraducción verificada.

## Orden de ataque
1. Buscador sobre el llm-gateway: «¿qué toca la red?» tiene que devolver las funciones rojas de red y ninguna más.
2. Comparación con una copia modificada a propósito: añadir un efecto de red a una función verde y comprobar que el informe lo canta primero.
3. Vuelta completa en un ejemplo pequeño: corrección en castellano, aplicación en Blood, retraducción y comparación.

## Hecho cuando
- El buscador responde sin falsos positivos en los cuatro ejemplos.
- La comparación detecta el cambio de semáforo provocado a propósito.
- Una corrección pedida en castellano se ve aplicada y retraducida, con antes y después.
- Todo determinista byte a byte, comprobado por test.
