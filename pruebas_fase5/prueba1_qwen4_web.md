# Blood Clear — `pruebas_fase5/prueba1_qwen4_web.blood`

- **Fichero:** `pruebas_fase5/prueba1_qwen4_web.blood`
- **Namespace:** `web_saludo`
- **Commit de Blood:** `c69945215f9fbb186d4158ba7a0a7e5def9183d8`

> **Resumen:** 3 función(es), 0 servicio(s) externo(s) · Efectos: `std.sys.Stdio`, `std.sys.IoError` · Riesgo máximo: **🟡 ÁMBAR**

## Funciones

<a id="web_saludo-doble_visitas-l3"></a>
### 🟢 VERDE `doble_visitas` (L3–L3)

*sin efectos declarados*

- **Qué entra:** `n: u64`
- **Qué devuelve:** `u64`
- **Efectos declarados:** ninguno
- **A quién llama:** ninguna llamada

<details>
<summary>Línea a línea (1 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 3 | `fn doble_visitas(n: u64) -> u64 { n + n }` | Define una función: qué datos recibe, qué hace y qué devuelve. |

</details>

<a id="web_saludo-acumular-l5"></a>
### 🟡 ÁMBAR `acumular` (L5–L8)

*sin efectos declarados*

- **Qué entra:** `x: u64`, `mut total: u64`
- **Qué devuelve:** `u64`
- **Efectos declarados:** ninguno
- **A quién llama:** ninguna llamada

<details>
<summary>Línea a línea (4 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 5 | `fn acumular(x: u64, mut total: u64) -> u64 {` | Permite modificar el contenido de una variable o parámetro en memoria local. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 6 | `    total = total + x` | **sin traducir** |
| 7 | `    total` | **sin traducir** |
| 8 | `}` | — |

</details>

<a id="web_saludo-main-l10"></a>
### 🟡 ÁMBAR `main` (L10–L12)

*needs:std.sys.Stdio, fails:std.sys.IoError*

- **Qué entra:** ninguno
- **Qué devuelve:** nada (`null`)
- **Efectos declarados:**
  - 🟡 ÁMBAR `needs:std.sys.Stdio` — Permite leer o escribir texto en la entrada/salida estándar de la consola.
  - 🟢 VERDE `fails:std.sys.IoError` — Error tipado de entrada/salida del sistema operativo (consola, archivo o socket).
- **A quién llama:**
  - `std.sys.Stdio.write_out` (🟡 ÁMBAR) — Escribe texto en la salida estándar (consola).

<details>
<summary>Línea a línea (3 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 10 | `pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {` | `std.sys.IoError`: Error tipado de entrada/salida del sistema operativo (consola, archivo o socket). · `std.sys.Stdio`: Permite leer o escribir texto en la entrada/salida estándar de la consola. · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Declara los errores tipados que esta función puede devolver si algo sale mal. · Hace visible esta función, tipo o constante fuera de su módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 11 | `    std.sys.Stdio.write_out("<h1>Hola desde Blood Clear</h1>\n")?` | `std.sys.Stdio.write_out`: Escribe texto en la salida estándar (consola). · `std.sys.Stdio`: Permite leer o escribir texto en la entrada/salida estándar de la consola. · Propaga o captura errores tipados (`fails`) sin ocultarlos. |
| 12 | `}` | — |

</details>

## Cierre y cobertura

### Líneas sin traducir (2)
- L6 (`acumular`): `total = total + x` — sin traducir
- L7 (`acumular`): `total` — sin traducir
