# Esquema del diccionario

Cada entrada, en YAML, con estos campos exactos:

```yaml
- id: fs.read_file            # identificador estable: módulo.orden
  blood: "fs.read_file(path)" # firma tal cual en Blood
  capa: libreria              # nucleo | libreria
  frase: "Lee un archivo entero y devuelve su contenido."
  efectos: [disco-lectura]    # disco-lectura | disco-escritura | red | reloj | procesos | borrado | consola | concurrencia | ffi | inseguro; [] = función pura, sin efectos secundarios
  riesgo: verde               # verde | ambar | rojo
  ejemplo: "let texto = fs.read_file(\"notas.txt\")"
  desde: "0.0.30"             # versión de Blood en la que apareció
  commit: "c6994521"          # commit contra el que se validó
  estado: vigente             # vigente | cambiada | retirada
```

Reglas:
- `capa: nucleo` va siempre en la skill (50-100 reglas). `capa: libreria` se consulta por módulo/efecto, nunca se vuelca entera al prompt: en 8 GB de VRAM reventaría el contexto.
- Sin campo `frase` verificado, la entrada no existe: lo desconocido se marca, no se rellena.
