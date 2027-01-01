# Blood Clear — `ejemplos/c-host/words.blood`

- **Fichero:** `ejemplos/c-host/words.blood`
- **Namespace:** `words`
- **Commit de Blood:** `c69945215f9fbb186d4158ba7a0a7e5def9183d8`

> **Resumen:** 5 función(es), 1 servicio(s) externo(s) · Efectos: `std.Unsafe`, `Visitor` · Riesgo máximo: **🔴 ROJO**

## Servicios externos

- 🔴 ROJO `priv` `extern service Visitor` (L5–L7): Declara funciones nativas externas (FFI/C) invocables desde Blood como un servicio tipado.
  - `word(f: u64, context: Option<std.ffi.MutPtr<()>>, word: [u8])` (L6)

## Funciones

<a id="words-split_words-l10"></a>
### 🟢 VERDE `split_words` (L10–L20)

*sin efectos declarados*

- **Qué entra:** `text: [u8]`
- **Qué devuelve:** `Vec<(u64, u64)>`
- **Efectos declarados:** ninguno
- **A quién llama:**
  - `text.len` — sin traducir
  - `words.push` — sin traducir

<details>
<summary>Línea a línea (11 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 10 | `priv fn split_words(text: [u8]) -> Vec<(u64, u64)> {` | Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 11 | `    let words: Vec<(u64, u64)> = []` | Crea una variable local y le asigna un valor. |
| 12 | `    let start = 0u64` | Crea una variable local y le asigna un valor. |
| 13 | `    for i in 0..text.len() + 1 {` | Recorre una lista o rango elemento a elemento repitiendo el bloque. |
| 14 | `        if i == text.len() \|\| text[i] == ' ' {` | Ejecuta un bloque u otro según si se cumple una condición. |
| 15 | `            if i > start { words.push((start, i)) }` | Ejecuta un bloque u otro según si se cumple una condición. |
| 16 | `            start = i + 1` | **sin traducir** |
| 17 | `        }` | — |
| 18 | `    }` | — |
| 19 | `    words` | **sin traducir** |
| 20 | `}` | — |

</details>

<a id="words-count-l22"></a>
### 🟢 VERDE `count` (L22–L23)

*sin efectos declarados*

- **Qué entra:** `text: [u8]`
- **Qué devuelve:** `u64`
- **Efectos declarados:** ninguno
- **A quién llama:**
  - `split_words(text).len` — sin traducir
  - [split_words](#words-split_words-l10) (🟢 VERDE) — Función definida en este fichero.

<details>
<summary>Línea a línea (2 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 22 | `@export("words_count")` | Exporta una función Blood con un nombre de símbolo C para que programas externos la llamen. |
| 23 | `pub fn count(text: [u8]) -> u64 { split_words(text).len() }` | Hace visible esta función, tipo o constante fuera de su módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |

</details>

<a id="words-average-l26"></a>
### 🟢 VERDE `average` (L26–L32)

*sin efectos declarados*

- **Qué entra:** `text: [u8]`
- **Qué devuelve:** `u64`
- **Efectos declarados:** ninguno
- **A quién llama:**
  - [split_words](#words-split_words-l10) (🟢 VERDE) — Función definida en este fichero.
  - `words.len` — sin traducir

<details>
<summary>Línea a línea (7 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 26 | `@export("words_average")` | Exporta una función Blood con un nombre de símbolo C para que programas externos la llamen. |
| 27 | `pub fn average(text: [u8]) -> u64 {` | Hace visible esta función, tipo o constante fuera de su módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 28 | `    let words = split_words(text)` | Crea una variable local y le asigna un valor. |
| 29 | `    let letters = 0u64` | Crea una variable local y le asigna un valor. |
| 30 | `    for (start, end) in words { letters += end - start }` | Recorre una lista o rango elemento a elemento repitiendo el bloque. |
| 31 | `    letters / words.len()` | **sin traducir** |
| 32 | `}` | — |

</details>

<a id="words-tidy-l35"></a>
### 🟡 ÁMBAR `tidy` (L35–L44)

*sin efectos declarados*

- **Qué entra:** `text: [u8]`, `mut out: [u8]`
- **Qué devuelve:** `u64`
- **Efectos declarados:** ninguno
- **A quién llama:**
  - [split_words](#words-split_words-l10) (🟢 VERDE) — Función definida en este fichero.
  - `tidied.len` — sin traducir
  - `tidied.push` — sin traducir
  - `tidied.push_bytes` — sin traducir
  - `std.slice.copy_bytes` (🟡 ÁMBAR) — Copia bytes desde un búfer origen hacia un búfer destino en memoria.

<details>
<summary>Línea a línea (10 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 35 | `@export("words_tidy")` | Exporta una función Blood con un nombre de símbolo C para que programas externos la llamen. |
| 36 | `pub fn tidy(text: [u8], mut out: [u8]) -> u64 {` | Permite modificar el contenido de una variable o parámetro en memoria local. · Hace visible esta función, tipo o constante fuera de su módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 37 | `    let tidied: Vec<u8> = []` | Crea una variable local y le asigna un valor. |
| 38 | `    for (start, end) in split_words(text) {` | Recorre una lista o rango elemento a elemento repitiendo el bloque. |
| 39 | `        if tidied.len() > 0 { tidied.push(' ') }` | Ejecuta un bloque u otro según si se cumple una condición. |
| 40 | `        tidied.push_bytes(text[start..end])` | **sin traducir** |
| 41 | `    }` | — |
| 42 | `    let _ = std.slice.copy_bytes(mut out, tidied)` | `std.slice.copy_bytes`: Copia bytes desde un búfer origen hacia un búfer destino en memoria. · Permite modificar el contenido de una variable o parámetro en memoria local. · Crea una variable local y le asigna un valor. |
| 43 | `    tidied.len()` | **sin traducir** |
| 44 | `}` | — |

</details>

<a id="words-each-l47"></a>
### 🔴 ROJO `each` (L47–L60)

*provides:std.Unsafe, provides:Visitor*

- **Qué entra:** `text: [u8]`, `visit: std.ffi.CFn<fn(Option<std.ffi.MutPtr<()>>, [u8])>`, `context: Option<std.ffi.MutPtr<()>>`
- **Qué devuelve:** nada (`null`)
- **Efectos declarados:**
  - 🔴 ROJO `provides:std.Unsafe` — Habilita operaciones sin garantías de seguridad de memoria (punteros crudos o llamadas FFI indirectas).
  - 🔴 ROJO `provides:Visitor` — Declara funciones nativas externas (FFI/C) invocables desde Blood como un servicio tipado.
- **A quién llama:**
  - [split_words](#words-split_words-l10) (🟢 VERDE) — Función definida en este fichero.
  - `Visitor.word` (🔴 ROJO) — Declara funciones nativas externas (FFI/C) invocables desde Blood como un servicio tipado.
  - `std.ffi.CFn.raw` (🔴 ROJO) — Extrae la dirección numérica cruda de un puntero a función C.

<details>
<summary>Línea a línea (14 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 47 | `@export("words_each")` | Exporta una función Blood con un nombre de símbolo C para que programas externos la llamen. |
| 48 | `pub fn each(` | Hace visible esta función, tipo o constante fuera de su módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 49 | `    text: [u8],` | **sin traducir** |
| 50 | `    visit: std.ffi.CFn<fn(Option<std.ffi.MutPtr<()>>, [u8])>,` | **sin traducir** |
| 51 | `    context: Option<std.ffi.MutPtr<()>>,` | **sin traducir** |
| 52 | `) {` | **sin traducir** |
| 53 | `    provide { std.Unsafe } {` | `std.Unsafe`: Habilita operaciones sin garantías de seguridad de memoria (punteros crudos o llamadas FFI indirectas). · Inyecta una implementación concreta de uno o varios servicios para todo el bloque de código interior. |
| 54 | `        provide { Visitor } {` | `Visitor` (extern service): Declara funciones nativas externas (FFI/C) invocables desde Blood como un servicio tipado. · Inyecta una implementación concreta de uno o varios servicios para todo el bloque de código interior. |
| 55 | `            for (start, end) in split_words(text) {` | Recorre una lista o rango elemento a elemento repitiendo el bloque. |
| 56 | `                Visitor.word(std.ffi.CFn.raw(visit), context, text[start..end])` | `std.ffi.CFn.raw`: Extrae la dirección numérica cruda de un puntero a función C. · `Visitor` (extern service): Declara funciones nativas externas (FFI/C) invocables desde Blood como un servicio tipado. |
| 57 | `            }` | — |
| 58 | `        }` | — |
| 59 | `    }` | — |
| 60 | `}` | — |

</details>

## Cierre y cobertura

### Líneas sin traducir (9)
- L16 (`split_words`): `start = i + 1` — sin traducir
- L19 (`split_words`): `words` — sin traducir
- L31 (`average`): `letters / words.len()` — sin traducir
- L40 (`tidy`): `tidied.push_bytes(text[start..end])` — sin traducir
- L43 (`tidy`): `tidied.len()` — sin traducir
- L49 (`each`): `text: [u8],` — sin traducir
- L50 (`each`): `visit: std.ffi.CFn<fn(Option<std.ffi.MutPtr<()>>, [u8])>,` — sin traducir
- L51 (`each`): `context: Option<std.ffi.MutPtr<()>>,` — sin traducir
- L52 (`each`): `) {` — sin traducir
