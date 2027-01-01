# Blood Clear — `ejemplos/c-library/main.blood`

- **Fichero:** `ejemplos/c-library/main.blood`
- **Namespace:** `stats`
- **Commit de Blood:** `c69945215f9fbb186d4158ba7a0a7e5def9183d8`

> **Resumen:** 3 función(es), 1 servicio(s) externo(s) · Efectos: `Stats`, `std.sys.Stdio`, `std.sys.IoError` · Riesgo máximo: **🔴 ROJO**

## Servicios externos

- 🔴 ROJO `extern service Stats` (L5–L8): Declara funciones nativas externas (FFI/C) invocables desde Blood como un servicio tipado.
  - `mean(xs: [f64]) -> f64` (L6)
  - `each(xs: [f64], visit: fn(f64, mut Above), mut ctx: Above)` (L7)

## Funciones

<a id="stats-count_above-l16"></a>
### 🟡 ÁMBAR `count_above` (L16–L18)

*sin efectos declarados*

- **Qué entra:** `x: f64`, `mut a: Above`
- **Qué devuelve:** nada (`null`)
- **Efectos declarados:** ninguno
- **A quién llama:** ninguna llamada

<details>
<summary>Línea a línea (3 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 16 | `fn count_above(x: f64, mut a: Above) {` | Permite modificar el contenido de una variable o parámetro en memoria local. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 17 | `    if x > a.limit { a.count += 1 }` | Ejecuta un bloque u otro según si se cumple una condición. |
| 18 | `}` | — |

</details>

<a id="stats-above_mean-l20"></a>
### 🔴 ROJO `above_mean` (L20–L24)

*needs:Stats*

- **Qué entra:** `xs: [f64]`
- **Qué devuelve:** `u64`
- **Efectos declarados:**
  - 🔴 ROJO `needs:Stats` — Declara funciones nativas externas (FFI/C) invocables desde Blood como un servicio tipado.
- **A quién llama:**
  - `Stats.mean` (🔴 ROJO) — Declara funciones nativas externas (FFI/C) invocables desde Blood como un servicio tipado.
  - `Stats.each` (🔴 ROJO) — Declara funciones nativas externas (FFI/C) invocables desde Blood como un servicio tipado.

<details>
<summary>Línea a línea (5 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 20 | `fn above_mean(xs: [f64]) -> u64 needs { Stats } {` | `Stats` (extern service): Declara funciones nativas externas (FFI/C) invocables desde Blood como un servicio tipado. · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 21 | `    let a = Above { limit: Stats.mean(xs), count: 0 }` | `Stats` (extern service): Declara funciones nativas externas (FFI/C) invocables desde Blood como un servicio tipado. · Crea una variable local y le asigna un valor. |
| 22 | `    Stats.each(xs, count_above, mut a)` | `Stats` (extern service): Declara funciones nativas externas (FFI/C) invocables desde Blood como un servicio tipado. · Permite modificar el contenido de una variable o parámetro en memoria local. |
| 23 | `    a.count` | **sin traducir** |
| 24 | `}` | — |

</details>

<a id="stats-main-l27"></a>
### 🔴 ROJO `main` (L27–L32)

*needs:std.sys.Stdio, fails:std.sys.IoError, provides:Stats*

- **Qué entra:** ninguno
- **Qué devuelve:** nada (`null`)
- **Efectos declarados:**
  - 🟡 ÁMBAR `needs:std.sys.Stdio` — Permite leer o escribir texto en la entrada/salida estándar de la consola.
  - 🟢 VERDE `fails:std.sys.IoError` — Error tipado de entrada/salida del sistema operativo (consola, archivo o socket).
  - 🔴 ROJO `provides:Stats` — Declara funciones nativas externas (FFI/C) invocables desde Blood como un servicio tipado.
- **A quién llama:**
  - `std.sys.Stdio.write_out` (🟡 ÁMBAR) — Escribe texto en la salida estándar (consola).
  - `Stats.mean` (🔴 ROJO) — Declara funciones nativas externas (FFI/C) invocables desde Blood como un servicio tipado.
  - [above_mean](#stats-above_mean-l20) (🔴 ROJO) — Función definida en este fichero.
  - `xs.len` — sin traducir

<details>
<summary>Línea a línea (6 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 27 | `pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {` | `std.sys.IoError`: Error tipado de entrada/salida del sistema operativo (consola, archivo o socket). · `std.sys.Stdio`: Permite leer o escribir texto en la entrada/salida estándar de la consola. · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Declara los errores tipados que esta función puede devolver si algo sale mal. · Hace visible esta función, tipo o constante fuera de su módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 28 | `    provide { Stats } {` | `Stats` (extern service): Declara funciones nativas externas (FFI/C) invocables desde Blood como un servicio tipado. · Inyecta una implementación concreta de uno o varios servicios para todo el bloque de código interior. |
| 29 | `        let xs: Vec<f64> = [2.0, 8.0, 5.0]` | Crea una variable local y le asigna un valor. |
| 30 | `        std.sys.Stdio.write_out("mean ${Stats.mean(xs)}, with ${above_mean(xs)} of ${xs.len()} above it\n")?` | `std.sys.Stdio.write_out`: Escribe texto en la salida estándar (consola). · `std.sys.Stdio`: Permite leer o escribir texto en la entrada/salida estándar de la consola. · `Stats` (extern service): Declara funciones nativas externas (FFI/C) invocables desde Blood como un servicio tipado. · Propaga o captura errores tipados (`fails`) sin ocultarlos. |
| 31 | `    }` | — |
| 32 | `}` | — |

</details>

## Cierre y cobertura

### Líneas sin traducir (1)
- L23 (`above_mean`): `a.count` — sin traducir
