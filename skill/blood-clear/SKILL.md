---
name: blood-clear
description: Escribe código en el lenguaje Blood (anomalyco/blood, commit c6994521 · 0.0.30) consultando el núcleo del diccionario y buscando de forma selectiva en la librería estándar, y audita siempre el resultado con el pipeline determinista (Lector + Diccionario + Compositor) antes de entregarlo al humano.
metadata:
  version: "1.0.0"
  scope: "blood:auditoria:ia-local"
  author: "Rubén (Tu máquina, Tus reglas / MyKOS)"
  tags: ["blood", "blood-clear", "castellano", "auditoria", "local-ai", "mykos"]
  blood_version: "0.0.30"
  blood_commit: "c69945215f9fbb186d4158ba7a0a7e5def9183d8"
---

# Skill Blood Clear — Sangre Clara (MyKOS)

**Regla suprema:** La IA escribe el código en Blood. **El pipeline determinista (Lector + Diccionario + Compositor) genera siempre la explicación en castellano y el semáforo de riesgo.** Nunca redactes tú la auditoría de seguridad ni ocultes efectos.

Ruta del proyecto: `/home/ruben/.mykos/cortex/workspace/blood-clear`
Python del proyecto: `/home/ruben/.mykos/cortex/workspace/blood-clear/.venv/bin/python`

---

## 1. Reglas Duras al Escribir Blood

1. **Solo construcciones verificadas:** usa únicamente sintaxis de la Capa 1 (Núcleo, abajo) u órdenes consultadas en la Capa 2 (`libreria.yaml`). Si algo no está en el diccionario, **no lo inventes**: avisa al humano o márcalo.
2. **Efectos explícitos siempre:** declara todos los servicios con `needs { ... }`, errores con `fails { ... }` e inyecciones con `provide { ... }`.
3. **Prohibido sin permiso expreso:** nunca uses `std.Unsafe`, `tls.Disabled`, red (`std.sys.Net`, `std.sys.Host`, `http.*`) ni borrado/procesos salvo que el usuario lo haya pedido de forma explícita.
4. **Prohibido volcar `libreria.yaml` entera al prompt:** en 8 GB de VRAM consulta solo el módulo o efecto necesario con `skill/consultar_libreria.py`.
5. **Auditoría obligatoria:** ningún fichero `.blood` se da por bueno hasta pasar `skill/auditar_propuesta.py` y mostrar al humano el semáforo (**🟢 verde / 🟡 ámbar / 🔴 rojo**) y la explicación generada por el Compositor.
6. **Sintaxis real de Blood (no escribir como Rust/C):**
   - `namespace nombre` es una línea suelta al principio, **sin llaves `{}`**.
   - `Package { ... }` solo va en `package.blood`, nunca mezclado con `namespace` ni `fn`.
   - **Sin punto y coma `;`** al final de las sentencias; el retorno es la última expresión del bloque (`a + b`, no `return a + b;`).
   - Ejemplo mínimo válido:
     ```blood
     namespace demo
     fn doble(n: u64) -> u64 { n + n }
     pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
         std.sys.Stdio.write_out("hola\n")?
     }
     test "ok" { assert doble(2) == 4 }
     ```

---

## 2. Capa 1 — Núcleo del Lenguaje Blood (`c6994521` · 27 reglas)

- `Package { name: "...", ... }` — Declara el manifiesto de un paquete Blood.
- `namespace <nombre>` — Agrupa funciones y tipos del fichero bajo un espacio de nombres.
- `fn <nombre>(<params>) -> <tipo> { ... }` — Define una función: entradas, cuerpo y retorno.
- `pub <declaracion>` — Hace visible la declaración fuera del módulo.
- `priv <declaracion>` — Restringe la declaración al uso interno del módulo.
- `needs { <Servicio1>, <Servicio2> }` — Declara servicios externos que la función necesita.
- `fails { <Error1>, <Error2> }` — Declara errores tipados que la función puede devolver.
- `provide { <Impl> } { ... }` — Inyecta implementaciones de servicios para el bloque interior.
- `extern service <Nombre> { fn ... = "<simbolo_c>" }` — **[rojo · ffi]** Declara funciones C externas.
- `layer <Nombre>: <Servicio> { ... }` — Implementa un servicio tipado reutilizable.
- `struct <Nombre> { campo: Tipo, ... }` — Estructura de datos con campos tipados.
- `enum <Nombre> { Var1, Var2(...) }` — Tipo suma con conjunto cerrado de variantes.
- `const <NOMBRE>: <Tipo> = <valor>` — Constante en tiempo de compilación.
- `let <nombre> = <valor>` — Variable local inmutable.
- `mut <variable>` — **[ámbar]** Permite modificar una variable o parámetro en memoria local.
- `move <valor>` — Transfiere ownership de un recurso sin copiarlo.
- `if <cond> { ... } else { ... }` — Rama condicional.
- `if <valor> is <Patron> { ... }` — Comprueba variante/patrón (p.ej. `.Some(x)`) y extrae su contenido.
- `for <elem> in <secuencia> { ... }` — Bucle sobre secuencia o rango (`0..n`).
- `try { ... }` / `<expr>?` — Propaga o captura errores tipados (`fails`).
- `scope { let t = fork { ... } }` — **[ámbar · concurrencia]** Tareas concurrentes estructuradas.
- `test "<descripcion>" { ... }` — Prueba automática verificable con `blood test`.
- `assert <condicion>` — Verifica condición en prueba o ejecución.
- `@derive(<Rasgo>)` — Genera implementaciones automáticas (p.ej. `Copy`).
- `@repr(C)` — **[ámbar · ffi]** Fija layout binario compatible con C.
- `@export("<simbolo>")` — **[ámbar · ffi]** Exporta función como símbolo C.
- `@indirect` — **[rojo · ffi, inseguro]** Llamada a puntero a función C.

---

## 3. Circuito Completo (4 pasos obligatorios)

1. **Consultar librería selectivamente** (solo si necesitas stdlib/http/sys):
   ```bash
   /home/ruben/.mykos/cortex/workspace/blood-clear/.venv/bin/python \
     /home/ruben/.mykos/cortex/workspace/blood-clear/skill/consultar_libreria.py \
     --modulo std.sys.Stdio --limite 8
   ```
2. **Escribir el fichero `.blood`** usando únicamente sintaxis del núcleo y las órdenes consultadas.
3. **Auditar y generar explicación determinista (MD + HTML):**
   ```bash
   /home/ruben/.mykos/cortex/workspace/blood-clear/.venv/bin/python \
     /home/ruben/.mykos/cortex/workspace/blood-clear/skill/auditar_propuesta.py \
     ruta/al/fichero.blood --permitir "consola" --out-dir salidas/
   ```
   - Si sale código de salida `2` (**🚨 ALERTAS BLOQUEANTES** por error de parseo o efecto no pedido), detente y corrige o avisa al humano.
4. **Si el humano pide una corrección en castellano (Fase 4):**
   ```bash
   /home/ruben/.mykos/cortex/workspace/blood-clear/.venv/bin/python \
     /home/ruben/.mykos/cortex/workspace/blood-clear/revision/blood_vuelta.py \
     antes.blood despues.blood --correccion "texto en castellano" --objetivo "ns.funcion"
   ```
