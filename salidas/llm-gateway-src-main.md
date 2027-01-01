# Blood Clear — `ejemplos/llm-gateway/src/main.blood`

- **Fichero:** `ejemplos/llm-gateway/src/main.blood`
- **Namespace:** `llm_gateway`
- **Commit de Blood:** `c69945215f9fbb186d4158ba7a0a7e5def9183d8`

> **Resumen:** 37 función(es), 0 servicio(s) externo(s) · Efectos: `Stop`, `std.sys.Net`, `http.server.Exchange`, `http.RouteConflict`, `http.server.WorkerHandler`, `http.InvalidHeader`, `std.Malformed`, `std.tasks.Tasks`, `http.client.HostLookup`, `std.sys.Poll`, `std.sys.Clock`, `std.sys.Random`, `std.sys.TlsRoots`, `http.server.SseHub.None`, `WorkerHandler.Gateway`, `http.server.WorkerLane.FromPool`, `tls.Disabled`, `Exchange.Gateway`, `http.server.Ticker.None`, `http.server.PipeLane.Live`, `std.sys.IoError`, `std.sys.Stdio`, `http.client.HostLookup.Cached`, `std.sys.Host`, `http.client.HostLookup.Dns`, `std.tasks.Tasks.Live` · Riesgo máximo: **🔴 ROJO**

## Funciones

<a id="llm_gateway-ceil_div-l59"></a>
### 🟢 VERDE `ceil_div` (L59–L59)

*sin efectos declarados*

- **Qué entra:** `a: u64`, `b: u64`
- **Qué devuelve:** `u64`
- **Efectos declarados:** ninguno
- **A quién llama:** ninguna llamada

<details>
<summary>Línea a línea (1 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 59 | `priv fn ceil_div(a: u64, b: u64) -> u64 requires a > 0 && b > 0 { 1 + (a - 1) / b }` | Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |

</details>

<a id="llm_gateway-plan_from-l61"></a>
### 🟢 VERDE `plan_from` (L61–L85)

*fails:Stop*

- **Qué entra:** `args: Cli`
- **Qué devuelve:** `Plan`
- **Efectos declarados:**
  - 🟢 VERDE `fails:Stop` — sin traducir
- **A quién llama:**
  - [ceil_div](#llm_gateway-ceil_div-l59) (🟢 VERDE) — Función definida en este fichero.
  - `std.num.min` (🟢 VERDE) — Devuelve el menor de dos números.

<details>
<summary>Línea a línea (25 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 61 | `priv fn plan_from(args: Cli) -> Plan fails { Stop } {` | Declara los errores tipados que esta función puede devolver si algo sale mal. · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 62 | `    let duration = args.duration_ms` | Crea una variable local y le asigna un valor. |
| 63 | `    if duration == 0 \|\| duration > MAX_DURATION_MS {` | Ejecuta un bloque u otro según si se cumple una condición. |
| 64 | `        fail Stop { message: "--duration-ms must be 1 to $MAX_DURATION_MS, got $duration" }` | **sin traducir** |
| 65 | `    }` | — |
| 66 | `    if (args.chunks ?? 1) == 0 \|\| (args.interval_ms ?? 1) == 0 {` | Ejecuta un bloque u otro según si se cumple una condición. |
| 67 | `        fail Stop { message: "--chunks and --interval-ms must be at least 1" }` | **sin traducir** |
| 68 | `    }` | — |
| 69 | `    let (chunks, interval_ms): (u64, u64) = match (args.chunks, args.interval_ms) {` | Crea una variable local y le asigna un valor. |
| 70 | `        (.Some(k), .Some(ms)) => (k, ms),` | **sin traducir** |
| 71 | `        (.Some(k), .None) => (k, ceil_div(duration, k)),` | Llama a `ceil_div` (definida en este fichero). |
| 72 | `        (.None, .Some(ms)) => (ceil_div(duration, ms), ms),` | Llama a `ceil_div` (definida en este fichero). |
| 73 | `        (.None, .None) => {` | **sin traducir** |
| 74 | `            let ms = std.num.min(DEFAULT_INTERVAL_MS, duration)` | `std.num.min`: Devuelve el menor de dos números. · Crea una variable local y le asigna un valor. |
| 75 | `            (ceil_div(duration, ms), ms)` | Llama a `ceil_div` (definida en este fichero). |
| 76 | `        },` | — |
| 77 | `    }` | — |
| 78 | `    if interval_ms > MAX_INTERVAL_MS {` | Ejecuta un bloque u otro según si se cumple una condición. |
| 79 | `        fail Stop { message: "tokens would be $interval_ms ms apart, above the $MAX_INTERVAL_MS ms this gateway's idle limit allows" }` | **sin traducir** |
| 80 | `    }` | — |
| 81 | `    if chunks > MAX_DURATION_MS / interval_ms {` | Ejecuta un bloque u otro según si se cumple una condición. |
| 82 | `        fail Stop { message: "$chunks tokens every $interval_ms ms would run for more than a day" }` | **sin traducir** |
| 83 | `    }` | — |
| 84 | `    Plan { streams: args.streams, chunks, interval_ns: interval_ms * 1_000_000 }` | **sin traducir** |
| 85 | `}` | — |

</details>

<a id="llm_gateway-explain-l88"></a>
### 🟢 VERDE `explain` (L88–L95)

*sin efectos declarados*

- **Qué entra:** `e: std.sys.IoError`
- **Qué devuelve:** `str`
- **Efectos declarados:** ninguno
- **A quién llama:**
  - `http.errno_of` — sin traducir

<details>
<summary>Línea a línea (8 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 88 | `priv fn explain(e: std.sys.IoError) -> str {` | `std.sys.IoError`: Error tipado de entrada/salida del sistema operativo (consola, archivo o socket). · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 89 | `    let code = http.errno_of(e)` | Crea una variable local y le asigna un valor. |
| 90 | `    if code == std.os.EMFILE \|\| code == std.os.ENFILE {` | Ejecuta un bloque u otro según si se cumple una condición. |
| 91 | `        "$e, so raise the limit, for example with \`ulimit -n 8192\`"` | **sin traducir** |
| 92 | `    } else {` | **sin traducir** |
| 93 | `        "$e"` | **sin traducir** |
| 94 | `    }` | — |
| 95 | `}` | — |

</details>

<a id="llm_gateway-check_descriptors-l99"></a>
### 🔴 ROJO `check_descriptors` (L99–L110)

*needs:std.sys.Net, fails:Stop*

- **Qué entra:** `need: u64`
- **Qué devuelve:** nada (`null`)
- **Efectos declarados:**
  - 🔴 ROJO `needs:std.sys.Net` — Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes).
  - 🟢 VERDE `fails:Stop` — sin traducir
- **A quién llama:**
  - `Vec.new_linear` (🟢 VERDE) — Crea un vector vacío de recursos lineales (que deben cerrarse explícitamente).
  - `Vec.drain_with` (🟡 ÁMBAR) — Vacía un vector aplicando una acción de limpieza a cada elemento antes de liberarlo.
  - `std.sys.Net.close_quiet` (🟡 ÁMBAR) — Cierra un descriptor de socket ignorando errores de cierre.
  - `std.sys.Net.socket` (🔴 ROJO) — Abre un nuevo socket de red en el sistema operativo.
  - `probes.push_linear` — sin traducir
  - [explain](#llm_gateway-explain-l88) (🟢 VERDE) — Función definida en este fichero.

<details>
<summary>Línea a línea (12 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 99 | `priv fn check_descriptors(need: u64) needs { std.sys.Net } fails { Stop } {` | `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Declara los errores tipados que esta función puede devolver si algo sale mal. · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 100 | `    let probes = Vec.new_linear<std.os.Fd>()` | `Vec.new_linear`: Crea un vector vacío de recursos lineales (que deben cerrarse explícitamente). · Crea una variable local y le asigna un valor. |
| 101 | `    defer {` | **sin traducir** |
| 102 | `        Vec.drain_with<std.os.Fd>(move probes) { move fd => std.sys.Net.close_quiet(move fd) }` | `std.sys.Net.close_quiet`: Cierra un descriptor de socket ignorando errores de cierre. · `Vec.drain_with`: Vacía un vector aplicando una acción de limpieza a cada elemento antes de liberarlo. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. |
| 103 | `    }` | — |
| 104 | `    for opened in 0..need {` | Recorre una lista o rango elemento a elemento repitiendo el bloque. |
| 105 | `        match (try std.sys.Net.socket(std.sys.IpFamily.V4, std.sys.SockKind.Stream)) {` | `std.sys.Net.socket`: Abre un nuevo socket de red en el sistema operativo. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). |
| 106 | `            .Ok(fd) => probes.push_linear(move fd),` | Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. |
| 107 | `            .Err(e) => fail Stop { message: "this run needs $need sockets but only $opened could be opened: ${explain(e)}" },` | Llama a `explain` (definida en este fichero). |
| 108 | `        }` | — |
| 109 | `    }` | — |
| 110 | `}` | — |

</details>

<a id="llm_gateway-exchange-gateway-routes-l115"></a>
### 🔴 ROJO `routes` (L115–L119)

*layer_service:http.server.Exchange, fails:http.RouteConflict*

- **Qué entra:** `mut b: http.RouterBuilder`
- **Qué devuelve:** nada (`null`)
- **Efectos declarados:**
  - 🔴 ROJO `layer_service:http.server.Exchange` — Define la tabla de rutas y planes de manejo de cuerpo de un servidor HTTP.
  - 🟢 VERDE `fails:http.RouteConflict` — Error tipado cuando dos rutas del servidor HTTP colisionan.
- **A quién llama:**
  - `b.add_with_plan` — sin traducir

<details>
<summary>Línea a línea (5 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 115 | `    fn routes(mut b: http.RouterBuilder) fails { http.RouteConflict } {` | `http.RouteConflict`: Error tipado cuando dos rutas del servidor HTTP colisionan. · Declara los errores tipados que esta función puede devolver si algo sale mal. · Permite modificar el contenido de una variable o parámetro en memoria local. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 116 | `        b.add_with_plan(http.Method.Post, "/v1/chat/completions", ROUTE_CHAT, http.BodyPlan.Worker {})?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. |
| 117 | `        b.add_with_plan(http.Method.Get, "/v1/stream", ROUTE_STREAM, http.BodyPlan.Worker {})?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. |
| 118 | `        b.add_with_plan(http.Method.Get, "/healthz", ROUTE_HEALTH, http.BodyPlan.Discard)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. |
| 119 | `    }` | — |

</details>

<a id="llm_gateway-exchange-gateway-handle-l122"></a>
### 🔴 ROJO `handle` (L122–L128)

*layer_service:http.server.Exchange*

- **Qué entra:** `meta: http.server.RequestMeta`, `mut _req: http.Request`, `_body: http.server.CompletedBody`
- **Qué devuelve:** `http.server.Outcome`
- **Efectos declarados:**
  - 🔴 ROJO `layer_service:http.server.Exchange` — Define la tabla de rutas y planes de manejo de cuerpo de un servidor HTTP.
- **A quién llama:**
  - `http.server.Outcome.Reply` — sin traducir
  - `http.Response.text` — sin traducir
  - `http.Response.status` — sin traducir

<details>
<summary>Línea a línea (7 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 122 | `    fn handle(meta: http.server.RequestMeta, mut _req: http.Request, _body: http.server.CompletedBody) -> http.server.Outcome {` | Permite modificar el contenido de una variable o parámetro en memoria local. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 123 | `        if meta.route_id == ROUTE_HEALTH {` | Ejecuta un bloque u otro según si se cumple una condición. |
| 124 | `            http.server.Outcome.Reply(http.Response.text(200u16, "ok"))` | Llama a `Reply` (definida en este fichero). |
| 125 | `        } else {` | **sin traducir** |
| 126 | `            http.server.Outcome.Reply(http.Response.status(meta.match_status))` | Llama a `Reply` (definida en este fichero). |
| 127 | `        }` | — |
| 128 | `    }` | — |

</details>

<a id="llm_gateway-workerhandler-gateway-handle-l133"></a>
### 🔴 ROJO `handle` (L133–L140)

*layer_service:http.server.WorkerHandler*

- **Qué entra:** `meta: http.server.RequestMeta`, `mut req: http.Request`, `_body: http.server.CompletedBody`
- **Qué devuelve:** `http.server.Outcome`
- **Efectos declarados:**
  - 🔴 ROJO `layer_service:http.server.WorkerHandler` — Define el manejador que procesa cada petición HTTP entrante en los hilos trabajadores.
- **A quién llama:**
  - [upstream_request](#llm_gateway-upstream_request-l144) (🔴 ROJO) — Función definida en este fichero.
  - `http.server.Outcome.Reply` — sin traducir
  - `http.Response.status` — sin traducir

<details>
<summary>Línea a línea (8 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 133 | `    fn handle(meta: http.server.RequestMeta, mut req: http.Request, _body: http.server.CompletedBody) -> http.server.Outcome {` | Permite modificar el contenido de una variable o parámetro en memoria local. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 134 | `        try {` | Propaga o captura errores tipados (`fails`) sin ocultarlos. |
| 135 | `            let request = upstream_request(upstream, meta.route_id, req)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Crea una variable local y le asigna un valor. |
| 136 | `            http.server.Outcome.Pipe { upstream: move request }` | Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. |
| 137 | `        } catch {` | **sin traducir** |
| 138 | `            _ => http.server.Outcome.Reply(http.Response.status(400u16)),` | Llama a `Reply` (definida en este fichero). |
| 139 | `        }` | — |
| 140 | `    }` | — |

</details>

<a id="llm_gateway-upstream_request-l144"></a>
### 🔴 ROJO `upstream_request` (L144–L162)

*fails:http.InvalidHeader, fails:std.Malformed*

- **Qué entra:** `origin: str`, `route: u32`, `req: http.Request`
- **Qué devuelve:** `http.ClientRequest`
- **Efectos declarados:**
  - 🟢 VERDE `fails:http.InvalidHeader` — Error tipado cuando una cabecera HTTP no cumple el formato válido.
  - 🟢 VERDE `fails:std.Malformed` — Error tipado que indica que los datos de entrada están mal formados o no se pueden analizar.
- **A quién llama:**
  - `std.bytes.to_str` (🟢 VERDE) — Convierte bytes UTF-8 en una cadena de texto.
  - `req.body_bytes` — sin traducir
  - `http.ClientRequest.post("$origin/v1/chat/completions").with_json_body` (🔴 ROJO) — Construye una petición HTTP POST para enviar datos a una URL.
  - `http.ClientRequest.post` (🔴 ROJO) — Construye una petición HTTP POST para enviar datos a una URL.
  - `req.query` — sin traducir
  - `query.is_empty` — sin traducir
  - `http.ClientRequest.get` (🔴 ROJO) — Construye una petición HTTP GET hacia una URL.
  - `req.header` — sin traducir
  - `out.with_header` — sin traducir
  - `out.with_timeout` — sin traducir
  - `http.ClientTimeout.streaming` — sin traducir

<details>
<summary>Línea a línea (19 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 144 | `priv fn upstream_request(origin: str, route: u32, req: http.Request) -> http.ClientRequest` | Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 145 | `    fails { http.InvalidHeader, std.Malformed }` | `http.InvalidHeader`: Error tipado cuando una cabecera HTTP no cumple el formato válido. · `std.Malformed`: Error tipado que indica que los datos de entrada están mal formados o no se pueden analizar. · Declara los errores tipados que esta función puede devolver si algo sale mal. |
| 146 | `{` | — |
| 147 | `    let out: http.ClientRequest = if route == ROUTE_CHAT {` | Ejecuta un bloque u otro según si se cumple una condición. · Crea una variable local y le asigna un valor. |
| 148 | `        let body = std.bytes.to_str(req.body_bytes())?` | `std.bytes.to_str`: Convierte bytes UTF-8 en una cadena de texto. · Propaga o captura errores tipados (`fails`) sin ocultarlos. · Crea una variable local y le asigna un valor. |
| 149 | `        http.ClientRequest.post("$origin/v1/chat/completions").with_json_body(body)` | `http.ClientRequest.post`: Construye una petición HTTP POST para enviar datos a una URL. |
| 150 | `    } else {` | **sin traducir** |
| 151 | `        let query = std.bytes.to_str(req.query())?` | `std.bytes.to_str`: Convierte bytes UTF-8 en una cadena de texto. · Propaga o captura errores tipados (`fails`) sin ocultarlos. · Crea una variable local y le asigna un valor. |
| 152 | `        if query.is_empty() {` | Ejecuta un bloque u otro según si se cumple una condición. |
| 153 | `            http.ClientRequest.get("$origin/v1/stream")` | `http.ClientRequest.get`: Construye una petición HTTP GET hacia una URL. |
| 154 | `        } else {` | **sin traducir** |
| 155 | `            http.ClientRequest.get("$origin/v1/stream?$query")` | `http.ClientRequest.get`: Construye una petición HTTP GET hacia una URL. |
| 156 | `        }` | — |
| 157 | `    }` | — |
| 158 | `    if req.header("Authorization") is .Some(credentials) {` | Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. |
| 159 | `        out = out.with_header("Authorization", credentials)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. |
| 160 | `    }` | — |
| 161 | `    out.with_timeout(http.ClientTimeout.streaming())` | **sin traducir** |
| 162 | `}` | — |

</details>

<a id="llm_gateway-resolve_workers-l166"></a>
### 🟡 ÁMBAR `resolve_workers` (L166–L182)

*needs:std.tasks.Tasks, fails:Stop*

- **Qué entra:** `wanted: u64`, `blocking: u64`
- **Qué devuelve:** `u64`
- **Efectos declarados:**
  - 🟡 ÁMBAR `needs:std.tasks.Tasks` — Usa el planificador de tareas concurrentes de Blood.
  - 🟢 VERDE `fails:Stop` — sin traducir
- **A quién llama:**
  - `http.server.WorkerPool.max_workers` — sin traducir
  - `std.tasks.Tasks.carrier_limit` (🟢 VERDE) — Consulta el número máximo de hilos portadores disponibles para tareas concurrentes.
  - `std.num.min` (🟢 VERDE) — Devuelve el menor de dos números.

<details>
<summary>Línea a línea (17 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 166 | `priv fn resolve_workers(wanted: u64, blocking: u64) -> u64 needs { std.tasks.Tasks } fails { Stop } {` | `std.tasks.Tasks`: Usa el planificador de tareas concurrentes de Blood. · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Declara los errores tipados que esta función puede devolver si algo sale mal. · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 167 | `    let limit = http.server.WorkerPool.max_workers()` | Crea una variable local y le asigna un valor. |
| 168 | `    if wanted > limit {` | Ejecuta un bloque u otro según si se cumple una condición. |
| 169 | `        fail Stop { message: "--workers $wanted is above this host's limit of $limit" }` | **sin traducir** |
| 170 | `    }` | — |
| 171 | `    let threads = std.tasks.Tasks.carrier_limit()` | `std.tasks.Tasks.carrier_limit`: Consulta el número máximo de hilos portadores disponibles para tareas concurrentes. · `std.tasks.Tasks`: Usa el planificador de tareas concurrentes de Blood. · Crea una variable local y le asigna un valor. |
| 172 | `    let workers = if wanted > 0 {` | Ejecuta un bloque u otro según si se cumple una condición. · Crea una variable local y le asigna un valor. |
| 173 | `        wanted` | **sin traducir** |
| 174 | `    } else {` | **sin traducir** |
| 175 | `        let free = if threads > blocking { threads - blocking } else { 1 }` | Ejecuta un bloque u otro según si se cumple una condición. · Crea una variable local y le asigna un valor. |
| 176 | `        std.num.min(DEFAULT_WORKERS, std.num.min(limit, free))` | `std.num.min`: Devuelve el menor de dos números. |
| 177 | `    }` | — |
| 178 | `    if workers + blocking > threads {` | Ejecuta un bloque u otro según si se cumple una condición. |
| 179 | `        fail Stop { message: "$workers workers and $blocking other tasks need more than this host's $threads threads" }` | **sin traducir** |
| 180 | `    }` | — |
| 181 | `    workers` | **sin traducir** |
| 182 | `}` | — |

</details>

<a id="llm_gateway-open_pool-l184"></a>
### 🟡 ÁMBAR `open_pool` (L184–L192)

*needs:std.tasks.Tasks, fails:Stop*

- **Qué entra:** `streams: u64`, `workers: u64`
- **Qué devuelve:** `http.server.WorkerPool`
- **Efectos declarados:**
  - 🟡 ÁMBAR `needs:std.tasks.Tasks` — Usa el planificador de tareas concurrentes de Blood.
  - 🟢 VERDE `fails:Stop` — sin traducir
- **A quién llama:**
  - `http.server.WorkerPool.new` — sin traducir

<details>
<summary>Línea a línea (9 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 184 | `priv fn open_pool(streams: u64, workers: u64) -> http.server.WorkerPool needs { std.tasks.Tasks } fails { Stop } {` | `std.tasks.Tasks`: Usa el planificador de tareas concurrentes de Blood. · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Declara los errores tipados que esta función puede devolver si algo sale mal. · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 185 | `    let config = http.server.WorkerConfig {` | Crea una variable local y le asigna un valor. |
| 186 | `        offload: http.server.OffloadOptions { max_in_flight: streams + 64 },` | **sin traducir** |
| 187 | `        workers,` | **sin traducir** |
| 188 | `    }` | — |
| 189 | `    http.server.WorkerPool.new(config) catch {` | **sin traducir** |
| 190 | `        http.server.WorkerLimitExceeded { requested, limit } => fail Stop { message: "$requested workers is above this host's limit of $limit" },` | **sin traducir** |
| 191 | `    }` | — |
| 192 | `}` | — |

</details>

<a id="llm_gateway-bind_gateway-l194"></a>
### 🔴 ROJO `bind_gateway` (L194–L200)

*needs:std.sys.Net, fails:Stop*

- **Qué entra:** `port: u16`, `streams: u64`
- **Qué devuelve:** `(http.server.BoundServer, http.server.Handle)`
- **Efectos declarados:**
  - 🔴 ROJO `needs:std.sys.Net` — Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes).
  - 🟢 VERDE `fails:Stop` — sin traducir
- **A quién llama:**
  - `http.server.BoundServer.bind` (🔴 ROJO) — Abre y vincula un servidor HTTP en una dirección y puerto de red.
  - [explain](#llm_gateway-explain-l88) (🟢 VERDE) — Función definida en este fichero.
  - `e.with_path` — sin traducir

<details>
<summary>Línea a línea (7 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 194 | `priv fn bind_gateway(port: u16, streams: u64) -> (http.server.BoundServer, http.server.Handle)` | Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 195 | `    needs { std.sys.Net } fails { Stop }` | `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Declara los errores tipados que esta función puede devolver si algo sale mal. |
| 196 | `{` | — |
| 197 | `    http.server.BoundServer.bind(http.server.Config { addr: http.LOOPBACK, port, max_conns: streams + 128 }) catch {` | `http.server.BoundServer.bind`: Abre y vincula un servidor HTTP en una dirección y puerto de red. |
| 198 | `        e => fail Stop { message: "could not listen on ${explain(e.with_path("127.0.0.1:$port"))}" },` | Llama a `explain` (definida en este fichero). |
| 199 | `    }` | — |
| 200 | `}` | — |

</details>

<a id="llm_gateway-run_gateway-l203"></a>
### 🔴 ROJO `run_gateway` (L203–L232)

*needs:http.client.HostLookup, needs:std.sys.Net, needs:std.sys.Poll (+12)*

- **Qué entra:** `srv: http.server.BoundServer`, `pool: http.server.WorkerPool`, `origin: str`, `streams: u64`
- **Qué devuelve:** nada (`null`)
- **Efectos declarados:**
  - 🔴 ROJO `needs:http.client.HostLookup` — Resuelve nombres de servidor remoto para el cliente HTTP (consultas DNS).
  - 🔴 ROJO `needs:std.sys.Net` — Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes).
  - 🔴 ROJO `needs:std.sys.Poll` — Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets.
  - 🟢 VERDE `needs:std.sys.Clock` — Permite consultar el reloj del sistema para medir tiempos o caducidades.
  - 🟢 VERDE `needs:std.sys.Random` — Solicita bytes aleatorios del generador del sistema operativo.
  - 🟢 VERDE `needs:std.sys.TlsRoots` — Lee el almacén de certificados raíz TLS del sistema para validar conexiones HTTPS.
  - 🟡 ÁMBAR `needs:std.tasks.Tasks` — Usa el planificador de tareas concurrentes de Blood.
  - 🟢 VERDE `fails:Stop` — sin traducir
  - 🟢 VERDE `provides:http.server.SseHub.None` — Desactiva el concentrador de eventos SSE (Server-Sent Events) en el servidor HTTP.
  - 🟢 VERDE `provides:WorkerHandler.Gateway(origin)` — sin traducir
  - 🔴 ROJO `provides:http.server.WorkerLane.FromPool(pool)` — Asigna un grupo de trabajadores para atender peticiones HTTP concurrentes.
  - 🔴 ROJO `provides:tls.Disabled` — Desactiva el cifrado TLS en el servidor HTTP (tráfico en claro, solo recomendable en local/pruebas).
  - 🟢 VERDE `provides:Exchange.Gateway` — sin traducir
  - 🟢 VERDE `provides:http.server.Ticker.None` — Desactiva el temporizador periódico interno del servidor HTTP.
  - 🔴 ROJO `provides:http.server.PipeLane.Live(pipe)` — Activa el carril de streaming/reenvío en vivo para peticiones HTTP de larga duración.
- **A quién llama:**
  - `http.client.ClientReactorConfig.default().with_allow_http(true).with_allow_private_ips` — sin traducir
  - `http.client.ClientReactorConfig.default().with_allow_http` — sin traducir
  - `http.client.ClientReactorConfig.default` — sin traducir
  - `WorkerHandler.Gateway` — sin traducir
  - `pool.run` — sin traducir
  - `pool.close` — sin traducir
  - `http.server.WorkerLane.FromPool` (🔴 ROJO) — Asigna un grupo de trabajadores para atender peticiones HTTP concurrentes.
  - `http.server.PipeLane.Live` (🔴 ROJO) — Activa el carril de streaming/reenvío en vivo para peticiones HTTP de larga duración.
  - `srv.run` — sin traducir
  - `workers.join_ok` — sin traducir
  - `fault.len` — sin traducir

<details>
<summary>Línea a línea (30 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 203 | `priv fn run_gateway(move srv: http.server.BoundServer, pool: http.server.WorkerPool, origin: str, streams: u64)` | Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 204 | `    needs { http.client.HostLookup, std.sys.Net, std.sys.Poll, std.sys.Clock, std.sys.Random, std.sys.TlsRoots, std.tasks.Tasks }` | `http.client.HostLookup`: Resuelve nombres de servidor remoto para el cliente HTTP (consultas DNS). · `std.sys.TlsRoots`: Lee el almacén de certificados raíz TLS del sistema para validar conexiones HTTPS. · `std.tasks.Tasks`: Usa el planificador de tareas concurrentes de Blood. · `std.sys.Random`: Solicita bytes aleatorios del generador del sistema operativo. · `std.sys.Clock`: Permite consultar el reloj del sistema para medir tiempos o caducidades. · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. |
| 205 | `    fails { Stop }` | Declara los errores tipados que esta función puede devolver si algo sale mal. |
| 206 | `{` | — |
| 207 | `    let pipe = http.server.PipeConfig {` | Crea una variable local y le asigna un valor. |
| 208 | `        client: http.client.ClientReactorConfig.default().with_allow_http(true).with_allow_private_ips(true),` | **sin traducir** |
| 209 | `        max_in_flight: streams + 64,` | **sin traducir** |
| 210 | `    }` | — |
| 211 | `    let fault: str = provide { http.server.SseHub.None, WorkerHandler.Gateway(origin) } {` | `http.server.SseHub.None`: Desactiva el concentrador de eventos SSE (Server-Sent Events) en el servidor HTTP. · Inyecta una implementación concreta de uno o varios servicios para todo el bloque de código interior. · Crea una variable local y le asigna un valor. |
| 212 | `        scope {` | Lanza tareas concurrentes estructuradas dentro de un ámbito que espera a que terminen. |
| 213 | `            let workers = fork { pool.run() }` | Lanza tareas concurrentes estructuradas dentro de un ámbito que espera a que terminen. · Crea una variable local y le asigna un valor. |
| 214 | `            defer pool.close()` | **sin traducir** |
| 215 | `            let ended: str = provide { http.server.WorkerLane.FromPool(pool) } {` | `http.server.WorkerLane.FromPool`: Asigna un grupo de trabajadores para atender peticiones HTTP concurrentes. · Inyecta una implementación concreta de uno o varios servicios para todo el bloque de código interior. · Crea una variable local y le asigna un valor. |
| 216 | `                provide { tls.Disabled, Exchange.Gateway, http.server.Ticker.None, http.server.PipeLane.Live(pipe) } {` | `http.server.PipeLane.Live`: Activa el carril de streaming/reenvío en vivo para peticiones HTTP de larga duración. · `http.server.Ticker.None`: Desactiva el temporizador periódico interno del servidor HTTP. · `tls.Disabled`: Desactiva el cifrado TLS en el servidor HTTP (tráfico en claro, solo recomendable en local/pruebas). · Inyecta una implementación concreta de uno o varios servicios para todo el bloque de código interior. |
| 217 | `                    try {` | Propaga o captura errores tipados (`fails`) sin ocultarlos. |
| 218 | `                        srv.run()?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. |
| 219 | `                        ""` | **sin traducir** |
| 220 | `                    } catch {` | **sin traducir** |
| 221 | `                        std.sys.IoError { kind, .. } => "$kind",` | `std.sys.IoError`: Error tipado de entrada/salida del sistema operativo (consola, archivo o socket). |
| 222 | `                        _ => "two routes conflict",` | **sin traducir** |
| 223 | `                    }` | — |
| 224 | `                }` | — |
| 225 | `            }` | — |
| 226 | `            pool.close()` | **sin traducir** |
| 227 | `            workers.join_ok()` | **sin traducir** |
| 228 | `            ended` | **sin traducir** |
| 229 | `        }` | — |
| 230 | `    }` | — |
| 231 | `    if fault.len() > 0 { fail Stop { message: "the gateway stopped: $fault" } }` | Ejecuta un bloque u otro según si se cumple una condición. |
| 232 | `}` | — |

</details>

<a id="llm_gateway-step-l244"></a>
### 🟢 VERDE `Step` (L244–L246)

*sin efectos declarados*

- **Qué entra:** `e: std.sys.IoError`
- **Qué devuelve:** `Step`
- **Efectos declarados:** ninguno
- **A quién llama:**
  - `e.is_interrupted` — sin traducir
  - `Step.Failed` — sin traducir
  - [explain](#llm_gateway-explain-l88) (🟢 VERDE) — Función definida en este fichero.

<details>
<summary>Línea a línea (3 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 244 | `priv fn Step.of_error(e: std.sys.IoError) -> Step {` | `std.sys.IoError`: Error tipado de entrada/salida del sistema operativo (consola, archivo o socket). · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 245 | `    if e.kind is std.sys.IoKind.WouldBlock \|\| e.is_interrupted() { Step.Blocked } else { Step.Failed(explain(e)) }` | Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. |
| 246 | `}` | — |

</details>

<a id="llm_gateway-conn-l256"></a>
### 🔴 ROJO `Conn` (L256–L261)

*needs:std.sys.Net*

- **Qué entra:** `mut c: Conn`, `fd: std.os.Fd`
- **Qué devuelve:** `Step`
- **Efectos declarados:**
  - 🔴 ROJO `needs:std.sys.Net` — Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes).
- **A quién llama:**
  - `std.sys.Net.recv_upto` (🔴 ROJO) — Recibe bytes desde un socket de red y los guarda en un búfer.
  - `Step.of_error` — sin traducir

<details>
<summary>Línea a línea (6 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 256 | `priv fn Conn.fill(mut c: Conn, fd: std.os.Fd) -> Step needs { std.sys.Net } {` | `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Permite modificar el contenido de una variable o parámetro en memoria local. · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 257 | `    match (try std.sys.Net.recv_upto(fd, mut c.rx, READ_BYTES)) {` | `std.sys.Net.recv_upto`: Recibe bytes desde un socket de red y los guarda en un búfer. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Permite modificar el contenido de una variable o parámetro en memoria local. |
| 258 | `        .Ok(n) => if n == 0 { Step.Eof } else { Step.Done },` | Ejecuta un bloque u otro según si se cumple una condición. |
| 259 | `        .Err(e) => Step.of_error(e),` | **sin traducir** |
| 260 | `    }` | — |
| 261 | `}` | — |

</details>

<a id="llm_gateway-conn-l264"></a>
### 🔴 ROJO `Conn` (L264–L274)

*needs:std.sys.Net*

- **Qué entra:** `mut c: Conn`, `fd: std.os.Fd`
- **Qué devuelve:** `Step`
- **Efectos declarados:**
  - 🔴 ROJO `needs:std.sys.Net` — Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes).
- **A quién llama:**
  - `c.tx.len` — sin traducir
  - `std.sys.Net.send_from` (🔴 ROJO) — Envía bytes por un socket de red.
  - `Step.of_error` — sin traducir
  - `c.tx.clear` — sin traducir

<details>
<summary>Línea a línea (11 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 264 | `priv fn Conn.flush(mut c: Conn, fd: std.os.Fd) -> Step needs { std.sys.Net } {` | `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Permite modificar el contenido de una variable o parámetro en memoria local. · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 265 | `    while c.sent < c.tx.len() {` | **sin traducir** |
| 266 | `        match (try std.sys.Net.send_from(fd, c.tx, c.sent)) {` | `std.sys.Net.send_from`: Envía bytes por un socket de red. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). |
| 267 | `            .Ok(n) => { c.sent += n },` | **sin traducir** |
| 268 | `            .Err(e) => return Step.of_error(e),` | **sin traducir** |
| 269 | `        }` | — |
| 270 | `    }` | — |
| 271 | `    c.tx.clear()` | **sin traducir** |
| 272 | `    c.sent = 0` | **sin traducir** |
| 273 | `    Step.Done` | **sin traducir** |
| 274 | `}` | — |

</details>

<a id="llm_gateway-has_head-l276"></a>
### 🟢 VERDE `has_head` (L276–L278)

*sin efectos declarados*

- **Qué entra:** `rx: [u8]`
- **Qué devuelve:** `bool`
- **Efectos declarados:** ninguno
- **A quién llama:**
  - `std.bytes.find` (🟢 VERDE) — Busca una subsecuencia de bytes dentro de otra.
  - `rx.len` — sin traducir

<details>
<summary>Línea a línea (3 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 276 | `priv fn has_head(rx: [u8]) -> bool {` | Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 277 | `    std.bytes.find(rx, 0, rx.len(), b"\r\n\r\n") < rx.len()` | `std.bytes.find`: Busca una subsecuencia de bytes dentro de otra. |
| 278 | `}` | — |

</details>

<a id="llm_gateway-watch-l281"></a>
### 🔴 ROJO `watch` (L281–L287)

*needs:std.sys.Poll, fails:std.sys.IoError*

- **Qué entra:** `slot: u64`, `interest: std.sys.Interest`, `fds: Vec<Option<std.os.Fd>>`, `mut poller: std.sys.Poller`
- **Qué devuelve:** nada (`null`)
- **Efectos declarados:**
  - 🔴 ROJO `needs:std.sys.Poll` — Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets.
  - 🟢 VERDE `fails:std.sys.IoError` — Error tipado de entrada/salida del sistema operativo (consola, archivo o socket).
- **A quién llama:**
  - `std.sys.Poll.modify_fd` (🟡 ÁMBAR) — Cambia los eventos vigilados para un socket ya registrado.
  - `fd.borrow` — sin traducir

<details>
<summary>Línea a línea (7 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 281 | `priv fn watch(slot: u64, interest: std.sys.Interest, fds: Vec<Option<std.os.Fd>>, mut poller: std.sys.Poller)` | `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Permite modificar el contenido de una variable o parámetro en memoria local. · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 282 | `    needs { std.sys.Poll } fails { std.sys.IoError }` | `std.sys.IoError`: Error tipado de entrada/salida del sistema operativo (consola, archivo o socket). · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Declara los errores tipados que esta función puede devolver si algo sale mal. |
| 283 | `{` | — |
| 284 | `    if fds[slot] is .Some(fd) {` | Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. |
| 285 | `        std.sys.Poll.modify_fd(mut poller, fd.borrow(), std.sys.Token { raw: slot }, interest)?` | `std.sys.Poll.modify_fd`: Cambia los eventos vigilados para un socket ya registrado. · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Propaga o captura errores tipados (`fails`) sin ocultarlos. · Permite modificar el contenido de una variable o parámetro en memoria local. |
| 286 | `    }` | — |
| 287 | `}` | — |

</details>

<a id="llm_gateway-adopt-l290"></a>
### 🔴 ROJO `adopt` (L290–L298)

*needs:std.sys.Poll, fails:std.sys.IoError*

- **Qué entra:** `fd: std.os.Fd`, `interest: std.sys.Interest`, `mut fds: Vec<Option<std.os.Fd>>`, `mut poller: std.sys.Poller`
- **Qué devuelve:** nada (`null`)
- **Efectos declarados:**
  - 🔴 ROJO `needs:std.sys.Poll` — Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets.
  - 🟢 VERDE `fails:std.sys.IoError` — Error tipado de entrada/salida del sistema operativo (consola, archivo o socket).
- **A quién llama:**
  - `fds.len_linear` — sin traducir
  - `fds.push_linear` — sin traducir
  - `std.sys.Poll.register_fd` (🟡 ÁMBAR) — Registra un descriptor de archivo o socket para vigilar eventos de lectura/escritura.
  - `held.borrow` — sin traducir

<details>
<summary>Línea a línea (9 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 290 | `priv fn adopt(move fd: std.os.Fd, interest: std.sys.Interest, mut fds: Vec<Option<std.os.Fd>>, mut poller: std.sys.Poller)` | `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. · Permite modificar el contenido de una variable o parámetro en memoria local. · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 291 | `    needs { std.sys.Poll } fails { std.sys.IoError }` | `std.sys.IoError`: Error tipado de entrada/salida del sistema operativo (consola, archivo o socket). · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Declara los errores tipados que esta función puede devolver si algo sale mal. |
| 292 | `{` | — |
| 293 | `    let slot = fds.len_linear()` | Crea una variable local y le asigna un valor. |
| 294 | `    fds.push_linear(.Some(move fd))` | Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. |
| 295 | `    if fds[slot] is .Some(held) {` | Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. |
| 296 | `        std.sys.Poll.register_fd(mut poller, held.borrow(), std.sys.Token { raw: slot }, interest)?` | `std.sys.Poll.register_fd`: Registra un descriptor de archivo o socket para vigilar eventos de lectura/escritura. · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Propaga o captura errores tipados (`fails`) sin ocultarlos. · Permite modificar el contenido de una variable o parámetro en memoria local. |
| 297 | `    }` | — |
| 298 | `}` | — |

</details>

<a id="llm_gateway-drop_fd-l300"></a>
### 🔴 ROJO `drop_fd` (L300–L306)

*needs:std.sys.Net, needs:std.sys.Poll*

- **Qué entra:** `slot: u64`, `mut fds: Vec<Option<std.os.Fd>>`, `mut poller: std.sys.Poller`
- **Qué devuelve:** nada (`null`)
- **Efectos declarados:**
  - 🔴 ROJO `needs:std.sys.Net` — Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes).
  - 🔴 ROJO `needs:std.sys.Poll` — Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets.
- **A quién llama:**
  - `std.mem.replace` (🟡 ÁMBAR) — Sustituye un valor en memoria por otro y devuelve el valor anterior.
  - `std.sys.Poll.deregister_fd` (🟡 ÁMBAR) — Deja de vigilar eventos sobre un socket registrado.
  - `fd.borrow` — sin traducir
  - `std.sys.Net.close_quiet` (🟡 ÁMBAR) — Cierra un descriptor de socket ignorando errores de cierre.

<details>
<summary>Línea a línea (7 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 300 | `priv fn drop_fd(slot: u64, mut fds: Vec<Option<std.os.Fd>>, mut poller: std.sys.Poller) needs { std.sys.Net, std.sys.Poll } {` | `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Permite modificar el contenido de una variable o parámetro en memoria local. · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 301 | `    let held = std.mem.replace<Option<std.os.Fd>>(mut fds[slot], .None)` | `std.mem.replace`: Sustituye un valor en memoria por otro y devuelve el valor anterior. · Permite modificar el contenido de una variable o parámetro en memoria local. · Crea una variable local y le asigna un valor. |
| 302 | `    if move held is .Some(fd) {` | Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. · Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. |
| 303 | `        let _ = try std.sys.Poll.deregister_fd(mut poller, fd.borrow())` | `std.sys.Poll.deregister_fd`: Deja de vigilar eventos sobre un socket registrado. · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Permite modificar el contenido de una variable o parámetro en memoria local. · Crea una variable local y le asigna un valor. |
| 304 | `        std.sys.Net.close_quiet(move fd)` | `std.sys.Net.close_quiet`: Cierra un descriptor de socket ignorando errores de cierre. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. |
| 305 | `    }` | — |
| 306 | `}` | — |

</details>

<a id="llm_gateway-close_all-l308"></a>
### 🔴 ROJO `close_all` (L308–L312)

*needs:std.sys.Net*

- **Qué entra:** `fds: Vec<Option<std.os.Fd>>`
- **Qué devuelve:** nada (`null`)
- **Efectos declarados:**
  - 🔴 ROJO `needs:std.sys.Net` — Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes).
- **A quién llama:**
  - `Vec.drain_with` (🟡 ÁMBAR) — Vacía un vector aplicando una acción de limpieza a cada elemento antes de liberarlo.
  - `std.sys.Net.close_quiet` (🟡 ÁMBAR) — Cierra un descriptor de socket ignorando errores de cierre.

<details>
<summary>Línea a línea (5 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 308 | `priv fn close_all(move fds: Vec<Option<std.os.Fd>>) needs { std.sys.Net } {` | `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 309 | `    Vec.drain_with<Option<std.os.Fd>>(move fds) { move held =>` | `Vec.drain_with`: Vacía un vector aplicando una acción de limpieza a cada elemento antes de liberarlo. · Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. |
| 310 | `        if move held is .Some(fd) { std.sys.Net.close_quiet(move fd) }` | `std.sys.Net.close_quiet`: Cierra un descriptor de socket ignorando errores de cierre. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. · Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. |
| 311 | `    }` | — |
| 312 | `}` | — |

</details>

<a id="llm_gateway-token_event-l327"></a>
### 🟢 VERDE `token_event` (L327–L327)

*sin efectos declarados*

- **Qué entra:** `k: u64`
- **Qué devuelve:** `str`
- **Efectos declarados:** ninguno
- **A quién llama:** ninguna llamada

<details>
<summary>Línea a línea (1 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 327 | `priv fn token_event(k: u64) -> str { "data: tok-$k\n\n" }` | Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |

</details>

<a id="llm_gateway-reply-l330"></a>
### 🟡 ÁMBAR `Reply` (L330–L335)

*sin efectos declarados*

- **Qué entra:** `mut r: Reply`, `chunks: u64`
- **Qué devuelve:** nada (`null`)
- **Efectos declarados:** ninguno
- **A quién llama:**
  - [token_event](#llm_gateway-token_event-l327) (🟢 VERDE) — Función definida en este fichero.
  - `r.io.tx.push_str` — sin traducir
  - `std.text.fmt_hex_u64` (🟢 VERDE) — Formatea un entero de 64 bits como texto hexadecimal.
  - `event.len` — sin traducir

<details>
<summary>Línea a línea (6 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 330 | `priv fn Reply.push_token(mut r: Reply, chunks: u64) {` | Permite modificar el contenido de una variable o parámetro en memoria local. · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 331 | `    let event = token_event(r.next)` | Crea una variable local y le asigna un valor. |
| 332 | `    r.io.tx.push_str("${std.text.fmt_hex_u64(event.len(), 1)}\r\n$event\r\n")` | `std.text.fmt_hex_u64`: Formatea un entero de 64 bits como texto hexadecimal. |
| 333 | `    r.next += 1` | **sin traducir** |
| 334 | `    if r.next == chunks { r.io.tx.push_str("0\r\n\r\n") }` | Ejecuta un bloque u otro según si se cumple una condición. |
| 335 | `}` | — |

</details>

<a id="llm_gateway-pump-l338"></a>
### 🔴 ROJO `pump` (L338–L352)

*needs:std.sys.Net, needs:std.sys.Poll, fails:std.sys.IoError*

- **Qué entra:** `slot: u64`, `chunks: u64`, `mut fds: Vec<Option<std.os.Fd>>`, `mut replies: Vec<Reply>`, `mut poller: std.sys.Poller`
- **Qué devuelve:** nada (`null`)
- **Efectos declarados:**
  - 🔴 ROJO `needs:std.sys.Net` — Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes).
  - 🔴 ROJO `needs:std.sys.Poll` — Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets.
  - 🟢 VERDE `fails:std.sys.IoError` — Error tipado de entrada/salida del sistema operativo (consola, archivo o socket).
- **A quién llama:**
  - `replies[slot].io.flush` — sin traducir
  - `Step.Failed` — sin traducir
  - [drop_fd](#llm_gateway-drop_fd-l300) (🔴 ROJO) — Función definida en este fichero.
  - `std.sys.Interest.of` — sin traducir
  - [watch](#llm_gateway-watch-l281) (🔴 ROJO) — Función definida en este fichero.
  - `readable.with` — sin traducir

<details>
<summary>Línea a línea (15 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 338 | `priv fn pump(slot: u64, chunks: u64, mut fds: Vec<Option<std.os.Fd>>, mut replies: Vec<Reply>, mut poller: std.sys.Poller)` | `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Permite modificar el contenido de una variable o parámetro en memoria local. · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 339 | `    needs { std.sys.Net, std.sys.Poll } fails { std.sys.IoError }` | `std.sys.IoError`: Error tipado de entrada/salida del sistema operativo (consola, archivo o socket). · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Declara los errores tipados que esta función puede devolver si algo sale mal. |
| 340 | `{` | — |
| 341 | `    let step: Step = if fds[slot] is .Some(fd) { replies[slot].io.flush(fd) } else { return }` | Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. · Crea una variable local y le asigna un valor. |
| 342 | `    let blocked = step is Step.Blocked` | Crea una variable local y le asigna un valor. |
| 343 | `    if step is Step.Failed(_) \|\| (!blocked && replies[slot].next == chunks) {` | Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. |
| 344 | `        drop_fd(slot, mut fds, mut poller)` | Permite modificar el contenido de una variable o parámetro en memoria local. |
| 345 | `        return` | **sin traducir** |
| 346 | `    }` | — |
| 347 | `    if blocked != replies[slot].blocked {` | Ejecuta un bloque u otro según si se cumple una condición. |
| 348 | `        replies[slot].blocked = blocked` | **sin traducir** |
| 349 | `        let readable = std.sys.Interest.of(.Readable)` | Crea una variable local y le asigna un valor. |
| 350 | `        watch(slot, if blocked { readable.with(.Writable) } else { readable }, fds, mut poller)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Ejecuta un bloque u otro según si se cumple una condición. · Permite modificar el contenido de una variable o parámetro en memoria local. |
| 351 | `    }` | — |
| 352 | `}` | — |

</details>

<a id="llm_gateway-accept_all-l354"></a>
### 🔴 ROJO `accept_all` (L354–L368)

*needs:std.sys.Net, needs:std.sys.Poll, fails:std.sys.IoError*

- **Qué entra:** `listener: std.os.Fd`, `mut fds: Vec<Option<std.os.Fd>>`, `mut replies: Vec<Reply>`, `mut poller: std.sys.Poller`
- **Qué devuelve:** nada (`null`)
- **Efectos declarados:**
  - 🔴 ROJO `needs:std.sys.Net` — Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes).
  - 🔴 ROJO `needs:std.sys.Poll` — Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets.
  - 🟢 VERDE `fails:std.sys.IoError` — Error tipado de entrada/salida del sistema operativo (consola, archivo o socket).
- **A quién llama:**
  - `std.sys.Net.accept_nonblocking` (🔴 ROJO) — Acepta una conexión de red entrante sin bloquear el hilo actual.
  - `e.is_interrupted` — sin traducir
  - `replies.push` — sin traducir
  - [adopt](#llm_gateway-adopt-l290) (🔴 ROJO) — Función definida en este fichero.
  - `std.sys.Interest.of` — sin traducir

<details>
<summary>Línea a línea (15 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 354 | `priv fn accept_all(listener: std.os.Fd, mut fds: Vec<Option<std.os.Fd>>, mut replies: Vec<Reply>, mut poller: std.sys.Poller)` | `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Permite modificar el contenido de una variable o parámetro en memoria local. · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 355 | `    needs { std.sys.Net, std.sys.Poll } fails { std.sys.IoError }` | `std.sys.IoError`: Error tipado de entrada/salida del sistema operativo (consola, archivo o socket). · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Declara los errores tipados que esta función puede devolver si algo sale mal. |
| 356 | `{` | — |
| 357 | `    loop {` | **sin traducir** |
| 358 | `        let fd: std.os.Fd = match (try std.sys.Net.accept_nonblocking(listener)) {` | `std.sys.Net.accept_nonblocking`: Acepta una conexión de red entrante sin bloquear el hilo actual. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Crea una variable local y le asigna un valor. |
| 359 | `            .Ok(peer) => move peer,` | Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. |
| 360 | `            .Err(e) => {` | **sin traducir** |
| 361 | `                if e.kind is std.sys.IoKind.WouldBlock \|\| e.is_interrupted() { return }` | Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. |
| 362 | `                fail e` | **sin traducir** |
| 363 | `            },` | — |
| 364 | `        }` | — |
| 365 | `        replies.push(Reply {})` | **sin traducir** |
| 366 | `        adopt(move fd, std.sys.Interest.of(.Readable), mut fds, mut poller)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. · Permite modificar el contenido de una variable o parámetro en memoria local. |
| 367 | `    }` | — |
| 368 | `}` | — |

</details>

<a id="llm_gateway-run_upstream-l371"></a>
### 🔴 ROJO `run_upstream` (L371–L421)

*needs:std.sys.Net, needs:std.sys.Poll, needs:std.sys.Clock (+1)*

- **Qué entra:** `listener: std.os.Fd`, `plan: Plan`, `stop: std.sync.Atomic<bool>`
- **Qué devuelve:** nada (`null`)
- **Efectos declarados:**
  - 🔴 ROJO `needs:std.sys.Net` — Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes).
  - 🔴 ROJO `needs:std.sys.Poll` — Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets.
  - 🟢 VERDE `needs:std.sys.Clock` — Permite consultar el reloj del sistema para medir tiempos o caducidades.
  - 🟢 VERDE `fails:std.sys.IoError` — Error tipado de entrada/salida del sistema operativo (consola, archivo o socket).
- **A quién llama:**
  - `std.sys.Net.set_nonblocking` (🔴 ROJO) — Configura un socket de red en modo no bloqueante.
  - `std.sys.Poll.open` (🟡 ÁMBAR) — Crea una instancia de vigilancia de eventos de E/S (epoll/kqueue).
  - `std.sys.Poll.close` (🟡 ÁMBAR) — Cierra y libera el descriptor del multiplexor de eventos.
  - `std.sys.Poll.register_fd` (🟡 ÁMBAR) — Registra un descriptor de archivo o socket para vigilar eventos de lectura/escritura.
  - `listener.borrow` — sin traducir
  - `std.sys.Interest.of` — sin traducir
  - `Vec.new_linear` (🟢 VERDE) — Crea un vector vacío de recursos lineales (que deben cerrarse explícitamente).
  - [close_all](#llm_gateway-close_all-l308) (🔴 ROJO) — Función definida en este fichero.
  - `std.sys.TimerHeap.new` — sin traducir
  - `stop.load` — sin traducir
  - `std.sys.Clock.now` (🟢 VERDE) — Lee el instante actual del reloj del sistema.
  - `timers.pop_due` — sin traducir
  - `replies[slot].push_token` — sin traducir
  - [pump](#llm_gateway-pump-l338) (🔴 ROJO) — Función definida en este fichero.
  - `timers.set` — sin traducir
  - `timers.next` — sin traducir
  - `std.num.min` (🟢 VERDE) — Devuelve el menor de dos números.
  - `std.sys.Poll.wait` (🟡 ÁMBAR) — Espera hasta que haya actividad de red/E/S o venza el tiempo límite.
  - `events.len` — sin traducir
  - [accept_all](#llm_gateway-accept_all-l354) (🔴 ROJO) — Función definida en este fichero.
  - `replies[slot].io.fill` — sin traducir
  - [has_head](#llm_gateway-has_head-l276) (🟢 VERDE) — Función definida en este fichero.
  - `replies[slot].io.rx.view_of` — sin traducir
  - `replies[slot].io.tx.push_str` — sin traducir
  - `Step.Failed` — sin traducir
  - [drop_fd](#llm_gateway-drop_fd-l300) (🔴 ROJO) — Función definida en este fichero.

<details>
<summary>Línea a línea (49 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 371 | `priv fn run_upstream(listener: std.os.Fd, plan: Plan, stop: std.sync.Atomic<bool>)` | Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 372 | `    needs { std.sys.Net, std.sys.Poll, std.sys.Clock } fails { std.sys.IoError }` | `std.sys.IoError`: Error tipado de entrada/salida del sistema operativo (consola, archivo o socket). · `std.sys.Clock`: Permite consultar el reloj del sistema para medir tiempos o caducidades. · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Declara los errores tipados que esta función puede devolver si algo sale mal. |
| 373 | `{` | — |
| 374 | `    std.sys.Net.set_nonblocking(listener, true)?` | `std.sys.Net.set_nonblocking`: Configura un socket de red en modo no bloqueante. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Propaga o captura errores tipados (`fails`) sin ocultarlos. |
| 375 | `    let poller = std.sys.Poll.open()?` | `std.sys.Poll.open`: Crea una instancia de vigilancia de eventos de E/S (epoll/kqueue). · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Propaga o captura errores tipados (`fails`) sin ocultarlos. · Crea una variable local y le asigna un valor. |
| 376 | `    defer { let _ = try std.sys.Poll.close(mut poller) }` | `std.sys.Poll.close`: Cierra y libera el descriptor del multiplexor de eventos. · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Permite modificar el contenido de una variable o parámetro en memoria local. · Crea una variable local y le asigna un valor. |
| 377 | `    std.sys.Poll.register_fd(mut poller, listener.borrow(), std.sys.Token { raw: LISTENER }, std.sys.Interest.of(.Readable))?` | `std.sys.Poll.register_fd`: Registra un descriptor de archivo o socket para vigilar eventos de lectura/escritura. · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Propaga o captura errores tipados (`fails`) sin ocultarlos. · Permite modificar el contenido de una variable o parámetro en memoria local. |
| 378 | `    let fds = Vec.new_linear<Option<std.os.Fd>>()` | `Vec.new_linear`: Crea un vector vacío de recursos lineales (que deben cerrarse explícitamente). · Crea una variable local y le asigna un valor. |
| 379 | `    defer close_all(move fds)` | Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. |
| 380 | `    let replies: Vec<Reply> = []` | Crea una variable local y le asigna un valor. |
| 381 | `    let timers = std.sys.TimerHeap.new()` | Crea una variable local y le asigna un valor. |
| 382 | `    let events: Vec<std.sys.PollEvent> = []` | `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Crea una variable local y le asigna un valor. |
| 384 | `    while !stop.load(std.sync.Ordering.Acquire) {` | **sin traducir** |
| 385 | `        let now = std.sys.Clock.now()` | `std.sys.Clock.now`: Lee el instante actual del reloj del sistema. · `std.sys.Clock`: Permite consultar el reloj del sistema para medir tiempos o caducidades. · Crea una variable local y le asigna un valor. |
| 386 | `        while timers.pop_due(now) is .Some(slot) {` | **sin traducir** |
| 387 | `            if fds[slot] is .None { continue }` | Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. |
| 388 | `            replies[slot].push_token(plan.chunks)` | **sin traducir** |
| 389 | `            pump(slot, plan.chunks, mut fds, mut replies, mut poller)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Permite modificar el contenido de una variable o parámetro en memoria local. |
| 390 | `            if replies[slot].next < plan.chunks {` | Ejecuta un bloque u otro según si se cumple una condición. |
| 391 | `                timers.set(slot, .Some(replies[slot].first_ns + replies[slot].next * plan.interval_ns))` | **sin traducir** |
| 392 | `            }` | — |
| 393 | `        }` | — |
| 395 | `        let due = timers.next() ?? (now + STOP_CHECK_NS)` | Crea una variable local y le asigna un valor. |
| 396 | `        let wait_ns: u64 = if due > now { std.num.min(due - now, STOP_CHECK_NS) } else { 0 }` | `std.num.min`: Devuelve el menor de dos números. · Ejecuta un bloque u otro según si se cumple una condición. · Crea una variable local y le asigna un valor. |
| 397 | `        let _ = std.sys.Poll.wait(mut poller, mut events, .Some(wait_ns))?` | `std.sys.Poll.wait`: Espera hasta que haya actividad de red/E/S o venza el tiempo límite. · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Propaga o captura errores tipados (`fails`) sin ocultarlos. · Permite modificar el contenido de una variable o parámetro en memoria local. · Crea una variable local y le asigna un valor. |
| 398 | `        for i in 0..events.len() {` | Recorre una lista o rango elemento a elemento repitiendo el bloque. |
| 399 | `            let slot = events[i].token.raw` | Crea una variable local y le asigna un valor. |
| 400 | `            if slot == LISTENER {` | Ejecuta un bloque u otro según si se cumple una condición. |
| 401 | `                accept_all(listener, mut fds, mut replies, mut poller)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Permite modificar el contenido de una variable o parámetro en memoria local. |
| 402 | `                continue` | **sin traducir** |
| 403 | `            }` | — |
| 404 | `            if replies[slot].blocked && events[i].writable {` | Ejecuta un bloque u otro según si se cumple una condición. |
| 405 | `                pump(slot, plan.chunks, mut fds, mut replies, mut poller)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Permite modificar el contenido de una variable o parámetro en memoria local. |
| 406 | `            }` | — |
| 407 | `            let step: Step = if fds[slot] is .Some(fd) { replies[slot].io.fill(fd) } else { continue }` | Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. · Crea una variable local y le asigna un valor. |
| 408 | `            match step {` | **sin traducir** |
| 409 | `                Step.Blocked => continue,` | **sin traducir** |
| 410 | `                Step.Done => {` | **sin traducir** |
| 411 | `                    if replies[slot].first_ns != 0 \|\| !has_head(replies[slot].io.rx.view_of()) { continue }` | Ejecuta un bloque u otro según si se cumple una condición. |
| 412 | `                    replies[slot].first_ns = std.sys.Clock.now() + plan.interval_ns` | `std.sys.Clock.now`: Lee el instante actual del reloj del sistema. · `std.sys.Clock`: Permite consultar el reloj del sistema para medir tiempos o caducidades. |
| 413 | `                    timers.set(slot, .Some(replies[slot].first_ns))` | **sin traducir** |
| 414 | `                    replies[slot].io.tx.push_str("HTTP/1.1 200 OK\r\nContent-Type: text/event-stream\r\nTransfer-Encoding: chunked\r\nConnection: close\r\n\r\n")` | **sin traducir** |
| 415 | `                    pump(slot, plan.chunks, mut fds, mut replies, mut poller)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Permite modificar el contenido de una variable o parámetro en memoria local. |
| 416 | `                },` | — |
| 417 | `                Step.Eof \| Step.Failed(_) => drop_fd(slot, mut fds, mut poller),` | Permite modificar el contenido de una variable o parámetro en memoria local. |
| 418 | `            }` | — |
| 419 | `        }` | — |
| 420 | `    }` | — |
| 421 | `}` | — |

</details>

<a id="llm_gateway-report-l450"></a>
### 🟢 VERDE `Report` (L450–L450)

*sin efectos declarados*

- **Qué entra:** `r: Report`
- **Qué devuelve:** `u64`
- **Efectos declarados:** ninguno
- **A quién llama:** ninguna llamada

<details>
<summary>Línea a línea (1 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 450 | `priv fn Report.settled(r: Report) -> u64 { r.completed + r.errors + r.premature }` | Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |

</details>

<a id="llm_gateway-report-l452"></a>
### 🟡 ÁMBAR `Report` (L452–L454)

*sin efectos declarados*

- **Qué entra:** `mut r: Report`, `message: str`
- **Qué devuelve:** nada (`null`)
- **Efectos declarados:** ninguno
- **A quién llama:**
  - `r.first_error.len` — sin traducir
  - `message.clone` — sin traducir

<details>
<summary>Línea a línea (3 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 452 | `priv fn Report.note(mut r: Report, message: str) {` | Permite modificar el contenido de una variable o parámetro en memoria local. · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 453 | `    if r.first_error.len() == 0 { r.first_error = message.clone() }` | Ejecuta un bloque u otro según si se cumple una condición. |
| 454 | `}` | — |

</details>

<a id="llm_gateway-report-l458"></a>
### 🟡 ÁMBAR `Report` (L458–L472)

*sin efectos declarados*

- **Qué entra:** `mut r: Report`, `id: u64`, `rx: [u8]`, `want: str`
- **Qué devuelve:** nada (`null`)
- **Efectos declarados:** ninguno
- **A quién llama:**
  - `http.parse_reply` — sin traducir
  - `r.note` — sin traducir
  - `rx.len` — sin traducir
  - `std.bytes.eq` (🟢 VERDE) — Compara dos secuencias de bytes y devuelve si son idénticas.
  - `reply.body.view_of` — sin traducir
  - `reply.body.len` — sin traducir
  - `want.len` — sin traducir

<details>
<summary>Línea a línea (15 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 458 | `priv fn Report.judge(mut r: Report, id: u64, rx: [u8], want: str) {` | Permite modificar el contenido de una variable o parámetro en memoria local. · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 459 | `    let reply: http.Reply = http.parse_reply(rx, false) catch {` | Crea una variable local y le asigna un valor. |
| 460 | `        _ => {` | **sin traducir** |
| 461 | `            r.premature += 1` | **sin traducir** |
| 462 | `            r.note("stream $id closed after ${rx.len()} bytes, before its reply ended")` | **sin traducir** |
| 463 | `            return` | **sin traducir** |
| 464 | `        },` | — |
| 465 | `    }` | — |
| 466 | `    if reply.status == 200 && std.bytes.eq(reply.body.view_of(), want) {` | `std.bytes.eq`: Compara dos secuencias de bytes y devuelve si son idénticas. · Ejecuta un bloque u otro según si se cumple una condición. |
| 467 | `        r.completed += 1` | **sin traducir** |
| 468 | `    } else {` | **sin traducir** |
| 469 | `        r.errors += 1` | **sin traducir** |
| 470 | `        r.note("stream $id got HTTP ${reply.status} with a ${reply.body.len()} byte body, expected 200 with ${want.len()} bytes of tokens")` | **sin traducir** |
| 471 | `    }` | — |
| 472 | `}` | — |

</details>

<a id="llm_gateway-stream-l475"></a>
### 🔴 ROJO `Stream` (L475–L487)

*needs:std.sys.Net*

- **Qué entra:** `mut s: Stream`, `fd: std.os.Fd`
- **Qué devuelve:** `Step`
- **Efectos declarados:**
  - 🔴 ROJO `needs:std.sys.Net` — Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes).
- **A quién llama:**
  - `std.sys.Net.connect_finish` (🔴 ROJO) — Completa y verifica el establecimiento de una conexión de red asíncrona.
  - `Step.Failed` — sin traducir
  - [explain](#llm_gateway-explain-l88) (🟢 VERDE) — Función definida en este fichero.
  - `s.io.flush` — sin traducir
  - `s.io.fill` — sin traducir
  - `std.bytes.starts_with` (🟢 VERDE) — Comprueba si una secuencia de bytes empieza por un prefijo dado.
  - `s.io.rx.view_of` — sin traducir
  - [has_head](#llm_gateway-has_head-l276) (🟢 VERDE) — Función definida en este fichero.

<details>
<summary>Línea a línea (13 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 475 | `priv fn Stream.advance(mut s: Stream, fd: std.os.Fd) -> Step needs { std.sys.Net } {` | `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Permite modificar el contenido de una variable o parámetro en memoria local. · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 476 | `    if s.phase is Phase.Dialing {` | Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. |
| 477 | `        if (try std.sys.Net.connect_finish(fd)) is .Err(e) { return Step.Failed(explain(e)) }` | `std.sys.Net.connect_finish`: Completa y verifica el establecimiento de una conexión de red asíncrona. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. |
| 478 | `        let sent = s.io.flush(fd)` | Crea una variable local y le asigna un valor. |
| 479 | `        if sent is Step.Done { s.phase = Phase.Waiting }` | Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. |
| 480 | `        return sent` | **sin traducir** |
| 481 | `    }` | — |
| 482 | `    let got = s.io.fill(fd)` | Crea una variable local y le asigna un valor. |
| 483 | `    if s.phase is Phase.Waiting && std.bytes.starts_with(s.io.rx.view_of(), b"HTTP/1.1 200 ") && has_head(s.io.rx.view_of()) {` | `std.bytes.starts_with`: Comprueba si una secuencia de bytes empieza por un prefijo dado. · Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. |
| 484 | `        s.phase = Phase.Streaming` | **sin traducir** |
| 485 | `    }` | — |
| 486 | `    got` | **sin traducir** |
| 487 | `}` | — |

</details>

<a id="llm_gateway-dial-l490"></a>
### 🔴 ROJO `dial` (L490–L502)

*needs:std.sys.Net, needs:std.sys.Poll, fails:std.sys.IoError*

- **Qué entra:** `port: u16`, `mut fds: Vec<Option<std.os.Fd>>`, `mut streams: Vec<Stream>`, `mut poller: std.sys.Poller`
- **Qué devuelve:** nada (`null`)
- **Efectos declarados:**
  - 🔴 ROJO `needs:std.sys.Net` — Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes).
  - 🔴 ROJO `needs:std.sys.Poll` — Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets.
  - 🟢 VERDE `fails:std.sys.IoError` — Error tipado de entrada/salida del sistema operativo (consola, archivo o socket).
- **A quién llama:**
  - `std.sys.Net.connect_start` (🔴 ROJO) — Inicia una conexión de red saliente hacia una dirección remota.
  - `std.sys.SocketAddr.localhost` — sin traducir
  - `io.tx.push_str` — sin traducir
  - `streams.len` — sin traducir
  - `streams.push` — sin traducir
  - [adopt](#llm_gateway-adopt-l290) (🔴 ROJO) — Función definida en este fichero.
  - `std.sys.Interest.of` — sin traducir

<details>
<summary>Línea a línea (13 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 490 | `priv fn dial(port: u16, mut fds: Vec<Option<std.os.Fd>>, mut streams: Vec<Stream>, mut poller: std.sys.Poller)` | `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Permite modificar el contenido de una variable o parámetro en memoria local. · Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 491 | `    needs { std.sys.Net, std.sys.Poll } fails { std.sys.IoError }` | `std.sys.IoError`: Error tipado de entrada/salida del sistema operativo (consola, archivo o socket). · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Declara los errores tipados que esta función puede devolver si algo sale mal. |
| 492 | `{` | — |
| 493 | `    let started = std.sys.Net.connect_start(std.sys.SocketAddr.localhost(port))?` | `std.sys.Net.connect_start`: Inicia una conexión de red saliente hacia una dirección remota. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Propaga o captura errores tipados (`fails`) sin ocultarlos. · Crea una variable local y le asigna un valor. |
| 494 | `    let fd: std.os.Fd = match move started {` | Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. · Crea una variable local y le asigna un valor. |
| 495 | `        std.os.TcpConnectStart.Connected { fd } => move fd,` | Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. |
| 496 | `        std.os.TcpConnectStart.InProgress { fd } => move fd,` | Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. |
| 497 | `    }` | — |
| 498 | `    let io = Conn {}` | Crea una variable local y le asigna un valor. |
| 499 | `    io.tx.push_str("GET /v1/stream?id=${streams.len()} HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n\r\n")` | **sin traducir** |
| 500 | `    streams.push(Stream { io: move io })` | Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. |
| 501 | `    adopt(move fd, std.sys.Interest.of(.Writable), mut fds, mut poller)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. · Permite modificar el contenido de una variable o parámetro en memoria local. |
| 502 | `}` | — |

</details>

<a id="llm_gateway-drive-l505"></a>
### 🔴 ROJO `drive` (L505–L563)

*needs:std.sys.Net, needs:std.sys.Poll, needs:std.sys.Clock (+1)*

- **Qué entra:** `port: u16`, `plan: Plan`
- **Qué devuelve:** `Report`
- **Efectos declarados:**
  - 🔴 ROJO `needs:std.sys.Net` — Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes).
  - 🔴 ROJO `needs:std.sys.Poll` — Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets.
  - 🟢 VERDE `needs:std.sys.Clock` — Permite consultar el reloj del sistema para medir tiempos o caducidades.
  - 🟢 VERDE `fails:std.sys.IoError` — Error tipado de entrada/salida del sistema operativo (consola, archivo o socket).
- **A quién llama:**
  - `std.sys.Poll.open` (🟡 ÁMBAR) — Crea una instancia de vigilancia de eventos de E/S (epoll/kqueue).
  - `std.sys.Poll.close` (🟡 ÁMBAR) — Cierra y libera el descriptor del multiplexor de eventos.
  - `Vec.new_linear` (🟢 VERDE) — Crea un vector vacío de recursos lineales (que deben cerrarse explícitamente).
  - [close_all](#llm_gateway-close_all-l308) (🔴 ROJO) — Función definida en este fichero.
  - `want.push` — sin traducir
  - [token_event](#llm_gateway-token_event-l327) (🟢 VERDE) — Función definida en este fichero.
  - `std.sys.Clock.now` (🟢 VERDE) — Lee el instante actual del reloj del sistema.
  - `report.settled` — sin traducir
  - `report.note` — sin traducir
  - `streams.len` — sin traducir
  - [dial](#llm_gateway-dial-l490) (🔴 ROJO) — Función definida en este fichero.
  - `std.sys.Poll.wait` (🟡 ÁMBAR) — Espera hasta que haya actividad de red/E/S o venza el tiempo límite.
  - `events.len` — sin traducir
  - `streams[id].advance` — sin traducir
  - [watch](#llm_gateway-watch-l281) (🔴 ROJO) — Función definida en este fichero.
  - `std.sys.Interest.of` — sin traducir
  - `std.num.max` (🟢 VERDE) — Devuelve el mayor de dos números.
  - `report.judge` — sin traducir
  - `streams[id].io.rx.view_of` — sin traducir
  - `Step.Failed` — sin traducir
  - [drop_fd](#llm_gateway-drop_fd-l300) (🔴 ROJO) — Función definida en este fichero.

<details>
<summary>Línea a línea (57 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 505 | `priv fn drive(port: u16, plan: Plan) -> Report` | Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 506 | `    needs { std.sys.Net, std.sys.Poll, std.sys.Clock } fails { std.sys.IoError }` | `std.sys.IoError`: Error tipado de entrada/salida del sistema operativo (consola, archivo o socket). · `std.sys.Clock`: Permite consultar el reloj del sistema para medir tiempos o caducidades. · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Declara los errores tipados que esta función puede devolver si algo sale mal. |
| 507 | `{` | — |
| 508 | `    let poller = std.sys.Poll.open()?` | `std.sys.Poll.open`: Crea una instancia de vigilancia de eventos de E/S (epoll/kqueue). · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Propaga o captura errores tipados (`fails`) sin ocultarlos. · Crea una variable local y le asigna un valor. |
| 509 | `    defer { let _ = try std.sys.Poll.close(mut poller) }` | `std.sys.Poll.close`: Cierra y libera el descriptor del multiplexor de eventos. · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Permite modificar el contenido de una variable o parámetro en memoria local. · Crea una variable local y le asigna un valor. |
| 510 | `    let fds = Vec.new_linear<Option<std.os.Fd>>()` | `Vec.new_linear`: Crea un vector vacío de recursos lineales (que deben cerrarse explícitamente). · Crea una variable local y le asigna un valor. |
| 511 | `    defer close_all(move fds)` | Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. |
| 512 | `    let streams: Vec<Stream> = []` | Crea una variable local y le asigna un valor. |
| 513 | `    let events: Vec<std.sys.PollEvent> = []` | `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Crea una variable local y le asigna un valor. |
| 514 | `    let want = ""` | Crea una variable local y le asigna un valor. |
| 515 | `    for k in 0..plan.chunks { want.push(token_event(k)) }` | Recorre una lista o rango elemento a elemento repitiendo el bloque. |
| 517 | `    let report = Report {}` | Crea una variable local y le asigna un valor. |
| 518 | `    let unanswered: u64 = 0` | Crea una variable local y le asigna un valor. |
| 519 | `    let live: u64 = 0` | Crea una variable local y le asigna un valor. |
| 520 | `    let start = std.sys.Clock.now()` | `std.sys.Clock.now`: Lee el instante actual del reloj del sistema. · `std.sys.Clock`: Permite consultar el reloj del sistema para medir tiempos o caducidades. · Crea una variable local y le asigna un valor. |
| 521 | `    let deadline = start + plan.chunks * plan.interval_ns + GRACE_NS` | Crea una variable local y le asigna un valor. |
| 522 | `    while report.settled() < plan.streams {` | **sin traducir** |
| 523 | `        let now = std.sys.Clock.now()` | `std.sys.Clock.now`: Lee el instante actual del reloj del sistema. · `std.sys.Clock`: Permite consultar el reloj del sistema para medir tiempos o caducidades. · Crea una variable local y le asigna un valor. |
| 524 | `        if now >= deadline {` | Ejecuta un bloque u otro según si se cumple una condición. |
| 525 | `            let stuck = plan.streams - report.settled()` | Crea una variable local y le asigna un valor. |
| 526 | `            report.errors += stuck` | **sin traducir** |
| 527 | `            report.note("$stuck streams were still unfinished ${GRACE_NS / 1_000_000_000} s after their last token was due")` | **sin traducir** |
| 528 | `            break` | **sin traducir** |
| 529 | `        }` | — |
| 530 | `        while streams.len() < plan.streams && unanswered < RAMP_WINDOW {` | **sin traducir** |
| 531 | `            dial(port, mut fds, mut streams, mut poller)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Permite modificar el contenido de una variable o parámetro en memoria local. |
| 532 | `            unanswered += 1` | **sin traducir** |
| 533 | `        }` | — |
| 535 | `        let _ = std.sys.Poll.wait(mut poller, mut events, .Some(deadline - now))?` | `std.sys.Poll.wait`: Espera hasta que haya actividad de red/E/S o venza el tiempo límite. · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · Propaga o captura errores tipados (`fails`) sin ocultarlos. · Permite modificar el contenido de una variable o parámetro en memoria local. · Crea una variable local y le asigna un valor. |
| 536 | `        for i in 0..events.len() {` | Recorre una lista o rango elemento a elemento repitiendo el bloque. |
| 537 | `            let id = events[i].token.raw` | Crea una variable local y le asigna un valor. |
| 538 | `            let before = streams[id].phase` | Crea una variable local y le asigna un valor. |
| 539 | `            let step: Step = if fds[id] is .Some(fd) { streams[id].advance(fd) } else { continue }` | Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. · Crea una variable local y le asigna un valor. |
| 540 | `            let after = streams[id].phase` | Crea una variable local y le asigna un valor. |
| 541 | `            if before is Phase.Dialing && after is Phase.Waiting {` | Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. |
| 542 | `                watch(id, std.sys.Interest.of(.Readable), fds, mut poller)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Permite modificar el contenido de una variable o parámetro en memoria local. |
| 543 | `            }` | — |
| 544 | `            if before is Phase.Waiting && after is Phase.Streaming {` | Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. |
| 545 | `                unanswered -= 1` | **sin traducir** |
| 546 | `                live += 1` | **sin traducir** |
| 547 | `                report.peak = std.num.max(report.peak, live)` | `std.num.max`: Devuelve el mayor de dos números. |
| 548 | `            }` | — |
| 549 | `            match step {` | **sin traducir** |
| 550 | `                Step.Done \| Step.Blocked => continue,` | **sin traducir** |
| 551 | `                Step.Eof => report.judge(id, streams[id].io.rx.view_of(), want),` | **sin traducir** |
| 552 | `                Step.Failed(error) => {` | **sin traducir** |
| 553 | `                    if after is Phase.Streaming { report.premature += 1 } else { report.errors += 1 }` | Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. |
| 554 | `                    report.note("stream $id failed: $error")` | **sin traducir** |
| 555 | `                },` | — |
| 556 | `            }` | — |
| 557 | `            if after is Phase.Streaming { live -= 1 } else { unanswered -= 1 }` | Comprueba si un valor encaja con una variante o patrón (como `.Some(x)`) y extrae su contenido. · Ejecuta un bloque u otro según si se cumple una condición. |
| 558 | `            drop_fd(id, mut fds, mut poller)` | Permite modificar el contenido de una variable o parámetro en memoria local. |
| 559 | `        }` | — |
| 560 | `    }` | — |
| 561 | `    report.elapsed_ms = (std.sys.Clock.now() - start) / 1_000_000` | `std.sys.Clock.now`: Lee el instante actual del reloj del sistema. · `std.sys.Clock`: Permite consultar el reloj del sistema para medir tiempos o caducidades. |
| 562 | `    report` | **sin traducir** |
| 563 | `}` | — |

</details>

<a id="llm_gateway-self_test-l568"></a>
### 🔴 ROJO `self_test` (L568–L627)

*needs:http.client.HostLookup, needs:std.sys.Net, needs:std.sys.Poll (+6)*

- **Qué entra:** `plan: Plan`, `workers: u64`
- **Qué devuelve:** `u8`
- **Efectos declarados:**
  - 🔴 ROJO `needs:http.client.HostLookup` — Resuelve nombres de servidor remoto para el cliente HTTP (consultas DNS).
  - 🔴 ROJO `needs:std.sys.Net` — Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes).
  - 🔴 ROJO `needs:std.sys.Poll` — Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets.
  - 🟢 VERDE `needs:std.sys.Clock` — Permite consultar el reloj del sistema para medir tiempos o caducidades.
  - 🟢 VERDE `needs:std.sys.Random` — Solicita bytes aleatorios del generador del sistema operativo.
  - 🟢 VERDE `needs:std.sys.TlsRoots` — Lee el almacén de certificados raíz TLS del sistema para validar conexiones HTTPS.
  - 🟡 ÁMBAR `needs:std.sys.Stdio` — Permite leer o escribir texto en la entrada/salida estándar de la consola.
  - 🟡 ÁMBAR `needs:std.tasks.Tasks` — Usa el planificador de tareas concurrentes de Blood.
  - 🟢 VERDE `fails:Stop` — sin traducir
- **A quién llama:**
  - [check_descriptors](#llm_gateway-check_descriptors-l99) (🔴 ROJO) — Función definida en este fichero.
  - `http.client.HostLookup.prewarm` (🔴 ROJO) — Resuelve nombres de servidor remoto para el cliente HTTP (consultas DNS).
  - [open_pool](#llm_gateway-open_pool-l184) (🟡 ÁMBAR) — Función definida en este fichero.
  - `pool.release` — sin traducir
  - `std.sys.Net.listen` (🔴 ROJO) — Pone un socket a escuchar conexiones de red entrantes en un puerto.
  - `std.sys.SocketAddr.localhost` — sin traducir
  - [explain](#llm_gateway-explain-l88) (🟢 VERDE) — Función definida en este fichero.
  - `std.sys.Net.close_quiet` (🟡 ÁMBAR) — Cierra un descriptor de socket ignorando errores de cierre.
  - `std.sys.Net.local_port` (🟢 VERDE) — Consulta el puerto local asignado a un socket de red.
  - [bind_gateway](#llm_gateway-bind_gateway-l194) (🔴 ROJO) — Función definida en este fichero.
  - `handle.release` — sin traducir
  - `srv.port` — sin traducir
  - `std.sync.Atomic.new` (🟡 ÁMBAR) — Crea una variable atómica segura para compartir entre tareas concurrentes.
  - [run_upstream](#llm_gateway-run_upstream-l371) (🔴 ROJO) — Función definida en este fichero.
  - `handle.shutdown` — sin traducir
  - [drive](#llm_gateway-drive-l505) (🔴 ROJO) — Función definida en este fichero.
  - [run_gateway](#llm_gateway-run_gateway-l203) (🔴 ROJO) — Función definida en este fichero.
  - `driver.join_ok` — sin traducir
  - `stop.store` — sin traducir
  - `upstream.join_ok` — sin traducir
  - `gateway_fault.len` — sin traducir
  - `upstream_fault.len` — sin traducir
  - `line.push` — sin traducir
  - `std.sys.Stdio.eprintln` (🟡 ÁMBAR) — Imprime una línea de texto en la salida estándar de errores (stderr).
  - `report.first_error.len` — sin traducir
  - `std.sys.Stdio.write_out` (🟡 ÁMBAR) — Escribe texto en la salida estándar (consola).

<details>
<summary>Línea a línea (58 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 568 | `priv fn self_test(plan: Plan, workers: u64) -> u8` | Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 569 | `    needs { http.client.HostLookup, std.sys.Net, std.sys.Poll, std.sys.Clock, std.sys.Random, std.sys.TlsRoots, std.sys.Stdio, std.tasks.Tasks }` | `http.client.HostLookup`: Resuelve nombres de servidor remoto para el cliente HTTP (consultas DNS). · `std.sys.TlsRoots`: Lee el almacén de certificados raíz TLS del sistema para validar conexiones HTTPS. · `std.tasks.Tasks`: Usa el planificador de tareas concurrentes de Blood. · `std.sys.Random`: Solicita bytes aleatorios del generador del sistema operativo. · `std.sys.Stdio`: Permite leer o escribir texto en la entrada/salida estándar de la consola. · `std.sys.Clock`: Permite consultar el reloj del sistema para medir tiempos o caducidades. · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. |
| 570 | `    fails { Stop }` | Declara los errores tipados que esta función puede devolver si algo sale mal. |
| 571 | `{` | — |
| 572 | `    // Each stream holds four sockets here: both ends of client to gateway and of gateway to upstream.` | — |
| 573 | `    check_descriptors(plan.streams * 4 + SPARE_DESCRIPTORS)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. |
| 574 | `    http.client.HostLookup.prewarm(["localhost", "127.0.0.1"]) catch {` | `http.client.HostLookup`: Resuelve nombres de servidor remoto para el cliente HTTP (consultas DNS). |
| 575 | `        _ => fail Stop { message: "could not resolve localhost" },` | **sin traducir** |
| 576 | `    }` | — |
| 577 | `    let pool = open_pool(plan.streams, workers)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Crea una variable local y le asigna un valor. |
| 578 | `    defer pool.release()` | **sin traducir** |
| 579 | `    let listener = std.sys.Net.listen(std.sys.SocketAddr.localhost(0u16), std.sys.ListenOptions { backlog: 4096 }) catch {` | `std.sys.Net.listen`: Pone un socket a escuchar conexiones de red entrantes en un puerto. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Crea una variable local y le asigna un valor. |
| 580 | `        e => fail Stop { message: "could not start the test upstream: ${explain(e)}" },` | Llama a `explain` (definida en este fichero). |
| 581 | `    }` | — |
| 582 | `    defer std.sys.Net.close_quiet(move listener)` | `std.sys.Net.close_quiet`: Cierra un descriptor de socket ignorando errores de cierre. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. |
| 583 | `    let upstream_port = std.sys.Net.local_port(listener) catch {` | `std.sys.Net.local_port`: Consulta el puerto local asignado a un socket de red. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Crea una variable local y le asigna un valor. |
| 584 | `        e => fail Stop { message: "could not start the test upstream: ${explain(e)}" },` | Llama a `explain` (definida en este fichero). |
| 585 | `    }` | — |
| 586 | `    let (srv, handle) = bind_gateway(0u16, plan.streams)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Crea una variable local y le asigna un valor. |
| 587 | `    defer handle.release()` | **sin traducir** |
| 588 | `    let port = srv.port()` | Crea una variable local y le asigna un valor. |
| 589 | `    let stop: std.sync.Atomic<bool> = std.sync.Atomic.new<bool>(false)` | `std.sync.Atomic.new`: Crea una variable atómica segura para compartir entre tareas concurrentes. · Crea una variable local y le asigna un valor. |
| 591 | `    let (report, gateway_fault, upstream_fault): (Report, str, str) = scope {` | Lanza tareas concurrentes estructuradas dentro de un ámbito que espera a que terminen. · Crea una variable local y le asigna un valor. |
| 592 | `        let upstream = fork {` | Lanza tareas concurrentes estructuradas dentro de un ámbito que espera a que terminen. · Crea una variable local y le asigna un valor. |
| 593 | `            let fault: str = try { run_upstream(listener, plan, stop)?; "" } catch { e => explain(e) }` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Crea una variable local y le asigna un valor. |
| 594 | `            fault` | **sin traducir** |
| 595 | `        }` | — |
| 596 | `        let driver = fork {` | Lanza tareas concurrentes estructuradas dentro de un ámbito que espera a que terminen. · Crea una variable local y le asigna un valor. |
| 597 | `            defer handle.shutdown()` | **sin traducir** |
| 598 | `            let seen: Report = try { drive(port, plan)? } catch {` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Crea una variable local y le asigna un valor. |
| 599 | `                e => Report { errors: plan.streams, first_error: explain(e) },` | Llama a `explain` (definida en este fichero). |
| 600 | `            }` | — |
| 601 | `            seen` | **sin traducir** |
| 602 | `        }` | — |
| 603 | `        // A host name rather than 127.0.0.1, because the cache never stores IP literals.` | — |
| 604 | `        let fault: str = try { run_gateway(move srv, pool, "http://localhost:$upstream_port", plan.streams)?; "" } catch {` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. · Crea una variable local y le asigna un valor. |
| 605 | `            Stop { message } => message,` | **sin traducir** |
| 606 | `        }` | — |
| 607 | `        let seen = driver.join_ok()` | Crea una variable local y le asigna un valor. |
| 608 | `        stop.store(true, std.sync.Ordering.Release)` | **sin traducir** |
| 609 | `        (seen, fault, upstream.join_ok())` | **sin traducir** |
| 610 | `    }` | — |
| 612 | `    let faulted = gateway_fault.len() > 0 \|\| upstream_fault.len() > 0` | Crea una variable local y le asigna un valor. |
| 613 | `    let passed = !faulted && report.completed == plan.streams && report.peak == plan.streams` | Crea una variable local y le asigna un valor. |
| 614 | `    let verdict = if passed { "PASS" } else { "FAIL" }` | Ejecuta un bloque u otro según si se cumple una condición. · Crea una variable local y le asigna un valor. |
| 615 | `    let line = "$verdict streams=${plan.streams} peak=${report.peak} workers=$workers elapsed_ms=${report.elapsed_ms} chunks_each=${plan.chunks}"` | Crea una variable local y le asigna un valor. |
| 616 | `    if !passed {` | Ejecuta un bloque u otro según si se cumple una condición. |
| 617 | `        line.push(" completed=${report.completed} errors=${report.errors} premature=${report.premature}")` | **sin traducir** |
| 618 | `        if gateway_fault.len() > 0 { std.sys.Stdio.eprintln("llm-gateway: $gateway_fault") }` | `std.sys.Stdio.eprintln`: Imprime una línea de texto en la salida estándar de errores (stderr). · `std.sys.Stdio`: Permite leer o escribir texto en la entrada/salida estándar de la consola. · Ejecuta un bloque u otro según si se cumple una condición. |
| 619 | `        if upstream_fault.len() > 0 { std.sys.Stdio.eprintln("llm-gateway: the test upstream stopped: $upstream_fault") }` | `std.sys.Stdio.eprintln`: Imprime una línea de texto en la salida estándar de errores (stderr). · `std.sys.Stdio`: Permite leer o escribir texto en la entrada/salida estándar de la consola. · Ejecuta un bloque u otro según si se cumple una condición. |
| 620 | `        if report.first_error.len() > 0 { std.sys.Stdio.eprintln("llm-gateway: first error: ${report.first_error}") }` | `std.sys.Stdio.eprintln`: Imprime una línea de texto en la salida estándar de errores (stderr). · `std.sys.Stdio`: Permite leer o escribir texto en la entrada/salida estándar de la consola. · Ejecuta un bloque u otro según si se cumple una condición. |
| 621 | `        if report.completed == plan.streams && report.peak < plan.streams {` | Ejecuta un bloque u otro según si se cumple una condición. |
| 622 | `            std.sys.Stdio.eprintln("llm-gateway: early streams ended before the last one opened, so raise --duration-ms")` | `std.sys.Stdio.eprintln`: Imprime una línea de texto en la salida estándar de errores (stderr). · `std.sys.Stdio`: Permite leer o escribir texto en la entrada/salida estándar de la consola. |
| 623 | `        }` | — |
| 624 | `    }` | — |
| 625 | `    let _ = try std.sys.Stdio.write_out("$line\n")` | `std.sys.Stdio.write_out`: Escribe texto en la salida estándar (consola). · `std.sys.Stdio`: Permite leer o escribir texto en la entrada/salida estándar de la consola. · Crea una variable local y le asigna un valor. |
| 626 | `    if passed { 0 } else { 1 }` | Ejecuta un bloque u otro según si se cumple una condición. |
| 627 | `}` | — |

</details>

<a id="llm_gateway-serve-l630"></a>
### 🔴 ROJO `serve` (L630–L652)

*needs:http.client.HostLookup, needs:std.sys.Net, needs:std.sys.Poll (+6)*

- **Qué entra:** `args: Cli`, `workers: u64`
- **Qué devuelve:** `u8`
- **Efectos declarados:**
  - 🔴 ROJO `needs:http.client.HostLookup` — Resuelve nombres de servidor remoto para el cliente HTTP (consultas DNS).
  - 🔴 ROJO `needs:std.sys.Net` — Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes).
  - 🔴 ROJO `needs:std.sys.Poll` — Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets.
  - 🟢 VERDE `needs:std.sys.Clock` — Permite consultar el reloj del sistema para medir tiempos o caducidades.
  - 🟢 VERDE `needs:std.sys.Random` — Solicita bytes aleatorios del generador del sistema operativo.
  - 🟢 VERDE `needs:std.sys.TlsRoots` — Lee el almacén de certificados raíz TLS del sistema para validar conexiones HTTPS.
  - 🟡 ÁMBAR `needs:std.sys.Stdio` — Permite leer o escribir texto en la entrada/salida estándar de la consola.
  - 🟡 ÁMBAR `needs:std.tasks.Tasks` — Usa el planificador de tareas concurrentes de Blood.
  - 🟢 VERDE `fails:Stop` — sin traducir
- **A quién llama:**
  - `args.upstream.clone` — sin traducir
  - `given.len` — sin traducir
  - `http.parse_url` — sin traducir
  - [check_descriptors](#llm_gateway-check_descriptors-l99) (🔴 ROJO) — Función definida en este fichero.
  - `http.client.HostLookup.prewarm` (🔴 ROJO) — Resuelve nombres de servidor remoto para el cliente HTTP (consultas DNS).
  - `url.host.clone` — sin traducir
  - [open_pool](#llm_gateway-open_pool-l184) (🟡 ÁMBAR) — Función definida en este fichero.
  - `pool.release` — sin traducir
  - [bind_gateway](#llm_gateway-bind_gateway-l194) (🔴 ROJO) — Función definida en este fichero.
  - `handle.release` — sin traducir
  - `http.origin` — sin traducir
  - `std.sys.Stdio.eprintln` (🟡 ÁMBAR) — Imprime una línea de texto en la salida estándar de errores (stderr).
  - `srv.port` — sin traducir
  - [run_gateway](#llm_gateway-run_gateway-l203) (🔴 ROJO) — Función definida en este fichero.

<details>
<summary>Línea a línea (23 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 630 | `priv fn serve(args: Cli, workers: u64) -> u8` | Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 631 | `    needs { http.client.HostLookup, std.sys.Net, std.sys.Poll, std.sys.Clock, std.sys.Random, std.sys.TlsRoots, std.sys.Stdio, std.tasks.Tasks }` | `http.client.HostLookup`: Resuelve nombres de servidor remoto para el cliente HTTP (consultas DNS). · `std.sys.TlsRoots`: Lee el almacén de certificados raíz TLS del sistema para validar conexiones HTTPS. · `std.tasks.Tasks`: Usa el planificador de tareas concurrentes de Blood. · `std.sys.Random`: Solicita bytes aleatorios del generador del sistema operativo. · `std.sys.Stdio`: Permite leer o escribir texto en la entrada/salida estándar de la consola. · `std.sys.Clock`: Permite consultar el reloj del sistema para medir tiempos o caducidades. · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. |
| 632 | `    fails { Stop }` | Declara los errores tipados que esta función puede devolver si algo sale mal. |
| 633 | `{` | — |
| 634 | `    let given = args.upstream.clone() ?? ""` | Crea una variable local y le asigna un valor. |
| 635 | `    if given.len() == 0 { fail Stop { message: "--serve needs --upstream, such as http://127.0.0.1:9000" } }` | Ejecuta un bloque u otro según si se cumple una condición. |
| 636 | `    let url = http.parse_url(given) catch {` | Crea una variable local y le asigna un valor. |
| 637 | `        http.BadUrl { .. } => fail Stop { message: "--upstream $given is not an http or https URL" },` | **sin traducir** |
| 638 | `    }` | — |
| 639 | `    if url.target != "/" { fail Stop { message: "--upstream takes an origin without a path, got $given" } }` | Ejecuta un bloque u otro según si se cumple una condición. |
| 640 | `    check_descriptors(args.streams * 2 + SPARE_DESCRIPTORS)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. |
| 641 | `    http.client.HostLookup.prewarm([url.host.clone()]) catch {` | `http.client.HostLookup`: Resuelve nombres de servidor remoto para el cliente HTTP (consultas DNS). |
| 642 | `        _ => fail Stop { message: "could not resolve ${url.host}" },` | **sin traducir** |
| 643 | `    }` | — |
| 644 | `    let pool = open_pool(args.streams, workers)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Crea una variable local y le asigna un valor. |
| 645 | `    defer pool.release()` | **sin traducir** |
| 646 | `    let (srv, handle) = bind_gateway(args.port, args.streams)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Crea una variable local y le asigna un valor. |
| 647 | `    defer handle.release()` | **sin traducir** |
| 648 | `    let origin = http.origin(url)` | Crea una variable local y le asigna un valor. |
| 649 | `    std.sys.Stdio.eprintln("llm-gateway: serving http://127.0.0.1:${srv.port()} from $origin with $workers workers, up to ${args.streams} streams")` | `std.sys.Stdio.eprintln`: Imprime una línea de texto en la salida estándar de errores (stderr). · `std.sys.Stdio`: Permite leer o escribir texto en la entrada/salida estándar de la consola. |
| 650 | `    run_gateway(move srv, pool, origin, args.streams)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. |
| 651 | `    0` | **sin traducir** |
| 652 | `}` | — |

</details>

<a id="llm_gateway-run-l654"></a>
### 🔴 ROJO `run` (L654–L673)

*needs:http.client.HostLookup, needs:std.sys.Net, needs:std.sys.Poll (+7)*

- **Qué entra:** `args: Cli`
- **Qué devuelve:** `u8`
- **Efectos declarados:**
  - 🔴 ROJO `needs:http.client.HostLookup` — Resuelve nombres de servidor remoto para el cliente HTTP (consultas DNS).
  - 🔴 ROJO `needs:std.sys.Net` — Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes).
  - 🔴 ROJO `needs:std.sys.Poll` — Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets.
  - 🟢 VERDE `needs:std.sys.Clock` — Permite consultar el reloj del sistema para medir tiempos o caducidades.
  - 🟢 VERDE `needs:std.sys.Random` — Solicita bytes aleatorios del generador del sistema operativo.
  - 🟢 VERDE `needs:std.sys.TlsRoots` — Lee el almacén de certificados raíz TLS del sistema para validar conexiones HTTPS.
  - 🟡 ÁMBAR `needs:std.sys.Stdio` — Permite leer o escribir texto en la entrada/salida estándar de la consola.
  - 🟡 ÁMBAR `needs:std.tasks.Tasks` — Usa el planificador de tareas concurrentes de Blood.
  - 🟢 VERDE `fails:Stop` — sin traducir
  - 🔴 ROJO `provides:http.client.HostLookup.Cached(HOST_TTL_NS)` — Provee resolución DNS con caché temporal para evitar consultas repetidas.
- **A quién llama:**
  - [resolve_workers](#llm_gateway-resolve_workers-l166) (🟡 ÁMBAR) — Función definida en este fichero.
  - `http.client.HostLookup.Cached` (🔴 ROJO) — Provee resolución DNS con caché temporal para evitar consultas repetidas.
  - [serve](#llm_gateway-serve-l630) (🔴 ROJO) — Función definida en este fichero.
  - [self_test](#llm_gateway-self_test-l568) (🔴 ROJO) — Función definida en este fichero.
  - [plan_from](#llm_gateway-plan_from-l61) (🟢 VERDE) — Función definida en este fichero.

<details>
<summary>Línea a línea (20 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 654 | `priv fn run(args: Cli) -> u8` | Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 655 | `    needs { http.client.HostLookup, std.sys.Net, std.sys.Poll, std.sys.Clock, std.sys.Random, std.sys.TlsRoots, std.sys.Stdio, std.tasks.Tasks }` | `http.client.HostLookup`: Resuelve nombres de servidor remoto para el cliente HTTP (consultas DNS). · `std.sys.TlsRoots`: Lee el almacén de certificados raíz TLS del sistema para validar conexiones HTTPS. · `std.tasks.Tasks`: Usa el planificador de tareas concurrentes de Blood. · `std.sys.Random`: Solicita bytes aleatorios del generador del sistema operativo. · `std.sys.Stdio`: Permite leer o escribir texto en la entrada/salida estándar de la consola. · `std.sys.Clock`: Permite consultar el reloj del sistema para medir tiempos o caducidades. · `std.sys.Poll`: Usa el multiplexor de eventos de E/S del sistema operativo (epoll/kqueue) para vigilar sockets. · `std.sys.Net`: Accede a la red del sistema operativo (sockets TCP/UDP, conexiones entrantes o salientes). · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. |
| 656 | `    fails { Stop }` | Declara los errores tipados que esta función puede devolver si algo sale mal. |
| 657 | `{` | — |
| 658 | `    if args.serve && args.self_test { fail Stop { message: "--serve and --self-test cannot be combined" } }` | Ejecuta un bloque u otro según si se cumple una condición. |
| 659 | `    if args.streams == 0 \|\| args.streams > MAX_STREAMS {` | Ejecuta un bloque u otro según si se cumple una condición. |
| 660 | `        fail Stop { message: "--streams must be 1 to $MAX_STREAMS, got ${args.streams}" }` | **sin traducir** |
| 661 | `    }` | — |
| 662 | `    // The reactor and the task that joins the workers. The self-test adds its upstream and driver.` | — |
| 663 | `    let blocking: u64 = if args.serve { 2 } else { 4 }` | Ejecuta un bloque u otro según si se cumple una condición. · Crea una variable local y le asigna un valor. |
| 664 | `    let workers = resolve_workers(args.workers, blocking)?` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Crea una variable local y le asigna un valor. |
| 665 | `    try {` | Propaga o captura errores tipados (`fails`) sin ocultarlos. |
| 666 | `        provide { http.client.HostLookup.Cached(HOST_TTL_NS) } {` | `http.client.HostLookup.Cached`: Provee resolución DNS con caché temporal para evitar consultas repetidas. · `http.client.HostLookup`: Resuelve nombres de servidor remoto para el cliente HTTP (consultas DNS). · Inyecta una implementación concreta de uno o varios servicios para todo el bloque de código interior. |
| 667 | `            if args.serve { serve(args, workers)? } else { self_test(plan_from(args)?, workers)? }` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Ejecuta un bloque u otro según si se cumple una condición. |
| 668 | `        }` | — |
| 669 | `    } catch {` | **sin traducir** |
| 670 | `        std.sys.IoError { kind, .. } => fail Stop { message: "could not start the host cache: $kind" },` | `std.sys.IoError`: Error tipado de entrada/salida del sistema operativo (consola, archivo o socket). |
| 671 | `        Stop { message } => fail Stop { message },` | **sin traducir** |
| 672 | `    }` | — |
| 673 | `}` | — |

</details>

<a id="llm_gateway-main-l675"></a>
### 🔴 ROJO `main` (L675–L685)

*needs:std.sys.Host, provides:http.client.HostLookup.Dns, provides:std.tasks.Tasks.Live*

- **Qué entra:** ninguno
- **Qué devuelve:** `u8`
- **Efectos declarados:**
  - 🔴 ROJO `needs:std.sys.Host` — Permite resolver nombres de dominio (DNS) a direcciones IP a través del sistema.
  - 🔴 ROJO `provides:http.client.HostLookup.Dns` — Provee resolución DNS real para el cliente HTTP.
  - 🟡 ÁMBAR `provides:std.tasks.Tasks.Live` — Provee el ejecutor real de tareas concurrentes en hilos del sistema.
- **A quién llama:**
  - `cli.try_parse_env_as` — sin traducir
  - `cli.report` — sin traducir
  - [run](#llm_gateway-run-l654) (🔴 ROJO) — Función definida en este fichero.
  - `std.sys.Stdio.eprintln` (🟡 ÁMBAR) — Imprime una línea de texto en la salida estándar de errores (stderr).

<details>
<summary>Línea a línea (11 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 675 | `pub fn main() -> u8 needs { std.sys.Host } {` | `std.sys.Host`: Permite resolver nombres de dominio (DNS) a direcciones IP a través del sistema. · Declara los servicios externos (red, reloj, consola, etc.) que esta función necesita para ejecutarse. · Hace visible esta función, tipo o constante fuera de su módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 676 | `    provide { http.client.HostLookup.Dns, std.tasks.Tasks.Live } {` | `http.client.HostLookup.Dns`: Provee resolución DNS real para el cliente HTTP. · `http.client.HostLookup`: Resuelve nombres de servidor remoto para el cliente HTTP (consultas DNS). · `std.tasks.Tasks.Live`: Provee el ejecutor real de tareas concurrentes en hilos del sistema. · `std.tasks.Tasks`: Usa el planificador de tareas concurrentes de Blood. · Inyecta una implementación concreta de uno o varios servicios para todo el bloque de código interior. |
| 677 | `        let args: Cli = try { cli.try_parse_env_as<Cli>("llm-gateway", "")? } catch { u => return cli.report(u) }` | Propaga o captura errores tipados (`fails`) sin ocultarlos. · Crea una variable local y le asigna un valor. |
| 678 | `        try { run(args)? } catch {` | Propaga o captura errores tipados (`fails`) sin ocultarlos. |
| 679 | `            Stop { message } => {` | **sin traducir** |
| 680 | `                std.sys.Stdio.eprintln("llm-gateway: $message")` | `std.sys.Stdio.eprintln`: Imprime una línea de texto en la salida estándar de errores (stderr). · `std.sys.Stdio`: Permite leer o escribir texto en la entrada/salida estándar de la consola. |
| 681 | `                2` | **sin traducir** |
| 682 | `            },` | — |
| 683 | `        }` | — |
| 684 | `    }` | — |
| 685 | `}` | — |

</details>

<a id="llm_gateway-test_cli-l687"></a>
### 🟢 VERDE `test_cli` (L687–L699)

*sin efectos declarados*

- **Qué entra:** `duration_ms: u64`, `chunks: Option<u64>`, `interval_ms: Option<u64>`
- **Qué devuelve:** `Cli`
- **Efectos declarados:** ninguno
- **A quién llama:** ninguna llamada

<details>
<summary>Línea a línea (13 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 687 | `priv fn test_cli(duration_ms: u64, chunks: Option<u64>, interval_ms: Option<u64>) -> Cli {` | Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 688 | `    Cli {` | **sin traducir** |
| 689 | `        self_test: false,` | **sin traducir** |
| 690 | `        serve: false,` | **sin traducir** |
| 691 | `        streams: 1024,` | **sin traducir** |
| 692 | `        duration_ms,` | **sin traducir** |
| 693 | `        interval_ms,` | **sin traducir** |
| 694 | `        chunks,` | **sin traducir** |
| 695 | `        workers: 0,` | **sin traducir** |
| 696 | `        upstream: .None,` | **sin traducir** |
| 697 | `        port: 8080,` | **sin traducir** |
| 698 | `    }` | — |
| 699 | `}` | — |

</details>

<a id="llm_gateway-test_request-l732"></a>
### 🔴 ROJO `test_request` (L732–L744)

*sin efectos declarados*

- **Qué entra:** `route: u32`, `raw: str`
- **Qué devuelve:** `Option<http.ClientRequest>`
- **Efectos declarados:** ninguno
- **A quién llama:**
  - `std.bytes.Bytes.with_capacity` (🟢 VERDE) — Reserva un búfer de bytes en memoria con capacidad inicial para `n` bytes.
  - `raw.len` — sin traducir
  - `rx.push_str` — sin traducir
  - `http.next_request` — sin traducir
  - `rx.view_of` — sin traducir
  - `rx.len` — sin traducir
  - `http.Request.from_wire` — sin traducir
  - [upstream_request](#llm_gateway-upstream_request-l144) (🔴 ROJO) — Función definida en este fichero.

<details>
<summary>Línea a línea (13 líneas)</summary>

| Línea | Código Blood | Explicación en castellano |
| ---: | :--- | :--- |
| 732 | `priv fn test_request(route: u32, raw: str) -> Option<http.ClientRequest> {` | Restringe esta función, servicio o capa al uso interno del propio módulo. · Define una función: qué datos recibe, qué hace y qué devuelve. |
| 733 | `    let rx: std.bytes.Bytes = std.bytes.Bytes.with_capacity(raw.len())` | `std.bytes.Bytes.with_capacity`: Reserva un búfer de bytes en memoria con capacidad inicial para `n` bytes. · Crea una variable local y le asigna un valor. |
| 734 | `    rx.push_str(raw)` | **sin traducir** |
| 735 | `    let scan: u64 = 0u64` | Crea una variable local y le asigna un valor. |
| 736 | `    match http.next_request(rx.view_of(), mut scan, rx.len()) {` | Permite modificar el contenido de una variable o parámetro en memoria local. |
| 737 | `        http.Parsed.Whole { req: wire } => {` | **sin traducir** |
| 738 | `            let req: http.Request = http.Request.from_wire(wire, move rx)` | Transfiere la propiedad (ownership) de un recurso o descriptor sin copiarlo. · Crea una variable local y le asigna un valor. |
| 739 | `            let res: Option<http.ClientRequest> = try upstream_request("http://127.0.0.1:9000", route, req)` | Crea una variable local y le asigna un valor. |
| 740 | `            res` | **sin traducir** |
| 741 | `        },` | — |
| 742 | `        _ => .None,` | **sin traducir** |
| 743 | `    }` | — |
| 744 | `}` | — |

</details>

## Cierre y cobertura

### Líneas sin traducir (118)
- L64 (`plan_from`): `fail Stop { message: "--duration-ms must be 1 to $MAX_DURATION_MS, got $duration" }` — sin traducir
- L67 (`plan_from`): `fail Stop { message: "--chunks and --interval-ms must be at least 1" }` — sin traducir
- L70 (`plan_from`): `(.Some(k), .Some(ms)) => (k, ms),` — sin traducir
- L73 (`plan_from`): `(.None, .None) => {` — sin traducir
- L79 (`plan_from`): `fail Stop { message: "tokens would be $interval_ms ms apart, above the $MAX_INTERVAL_MS ms this gateway's idle limit allows" }` — sin traducir
- L82 (`plan_from`): `fail Stop { message: "$chunks tokens every $interval_ms ms would run for more than a day" }` — sin traducir
- L84 (`plan_from`): `Plan { streams: args.streams, chunks, interval_ns: interval_ms * 1_000_000 }` — sin traducir
- L91 (`explain`): `"$e, so raise the limit, for example with `ulimit -n 8192`"` — sin traducir
- L92 (`explain`): `} else {` — sin traducir
- L93 (`explain`): `"$e"` — sin traducir
- L101 (`check_descriptors`): `defer {` — sin traducir
- L125 (`handle`): `} else {` — sin traducir
- L137 (`handle`): `} catch {` — sin traducir
- L150 (`upstream_request`): `} else {` — sin traducir
- L154 (`upstream_request`): `} else {` — sin traducir
- L161 (`upstream_request`): `out.with_timeout(http.ClientTimeout.streaming())` — sin traducir
- L169 (`resolve_workers`): `fail Stop { message: "--workers $wanted is above this host's limit of $limit" }` — sin traducir
- L173 (`resolve_workers`): `wanted` — sin traducir
- L174 (`resolve_workers`): `} else {` — sin traducir
- L179 (`resolve_workers`): `fail Stop { message: "$workers workers and $blocking other tasks need more than this host's $threads threads" }` — sin traducir
- L181 (`resolve_workers`): `workers` — sin traducir
- L186 (`open_pool`): `offload: http.server.OffloadOptions { max_in_flight: streams + 64 },` — sin traducir
- L187 (`open_pool`): `workers,` — sin traducir
- L189 (`open_pool`): `http.server.WorkerPool.new(config) catch {` — sin traducir
- L190 (`open_pool`): `http.server.WorkerLimitExceeded { requested, limit } => fail Stop { message: "$requested workers is above this host's limit of $limit" },` — sin traducir
- L208 (`run_gateway`): `client: http.client.ClientReactorConfig.default().with_allow_http(true).with_allow_private_ips(true),` — sin traducir
- L209 (`run_gateway`): `max_in_flight: streams + 64,` — sin traducir
- L214 (`run_gateway`): `defer pool.close()` — sin traducir
- L219 (`run_gateway`): `""` — sin traducir
- L220 (`run_gateway`): `} catch {` — sin traducir
- L222 (`run_gateway`): `_ => "two routes conflict",` — sin traducir
- L226 (`run_gateway`): `pool.close()` — sin traducir
- L227 (`run_gateway`): `workers.join_ok()` — sin traducir
- L228 (`run_gateway`): `ended` — sin traducir
- L259 (`Conn`): `.Err(e) => Step.of_error(e),` — sin traducir
- L265 (`Conn`): `while c.sent < c.tx.len() {` — sin traducir
- L267 (`Conn`): `.Ok(n) => { c.sent += n },` — sin traducir
- L268 (`Conn`): `.Err(e) => return Step.of_error(e),` — sin traducir
- L271 (`Conn`): `c.tx.clear()` — sin traducir
- L272 (`Conn`): `c.sent = 0` — sin traducir
- L273 (`Conn`): `Step.Done` — sin traducir
- L333 (`Reply`): `r.next += 1` — sin traducir
- L345 (`pump`): `return` — sin traducir
- L348 (`pump`): `replies[slot].blocked = blocked` — sin traducir
- L357 (`accept_all`): `loop {` — sin traducir
- L360 (`accept_all`): `.Err(e) => {` — sin traducir
- L362 (`accept_all`): `fail e` — sin traducir
- L365 (`accept_all`): `replies.push(Reply {})` — sin traducir
- L384 (`run_upstream`): `while !stop.load(std.sync.Ordering.Acquire) {` — sin traducir
- L386 (`run_upstream`): `while timers.pop_due(now) is .Some(slot) {` — sin traducir
- L388 (`run_upstream`): `replies[slot].push_token(plan.chunks)` — sin traducir
- L391 (`run_upstream`): `timers.set(slot, .Some(replies[slot].first_ns + replies[slot].next * plan.interval_ns))` — sin traducir
- L402 (`run_upstream`): `continue` — sin traducir
- L408 (`run_upstream`): `match step {` — sin traducir
- L409 (`run_upstream`): `Step.Blocked => continue,` — sin traducir
- L410 (`run_upstream`): `Step.Done => {` — sin traducir
- L413 (`run_upstream`): `timers.set(slot, .Some(replies[slot].first_ns))` — sin traducir
- L414 (`run_upstream`): `replies[slot].io.tx.push_str("HTTP/1.1 200 OK\r\nContent-Type: text/event-stream\r\nTransfer-Encoding: chunked\r\nConnection: close\r\n\r\n")` — sin traducir
- L460 (`Report`): `_ => {` — sin traducir
- L461 (`Report`): `r.premature += 1` — sin traducir
- L462 (`Report`): `r.note("stream $id closed after ${rx.len()} bytes, before its reply ended")` — sin traducir
- L463 (`Report`): `return` — sin traducir
- L467 (`Report`): `r.completed += 1` — sin traducir
- L468 (`Report`): `} else {` — sin traducir
- L469 (`Report`): `r.errors += 1` — sin traducir
- L470 (`Report`): `r.note("stream $id got HTTP ${reply.status} with a ${reply.body.len()} byte body, expected 200 with ${want.len()} bytes of tokens")` — sin traducir
- L480 (`Stream`): `return sent` — sin traducir
- L484 (`Stream`): `s.phase = Phase.Streaming` — sin traducir
- L486 (`Stream`): `got` — sin traducir
- L499 (`dial`): `io.tx.push_str("GET /v1/stream?id=${streams.len()} HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n\r\n")` — sin traducir
- L522 (`drive`): `while report.settled() < plan.streams {` — sin traducir
- L526 (`drive`): `report.errors += stuck` — sin traducir
- L527 (`drive`): `report.note("$stuck streams were still unfinished ${GRACE_NS / 1_000_000_000} s after their last token was due")` — sin traducir
- L528 (`drive`): `break` — sin traducir
- L530 (`drive`): `while streams.len() < plan.streams && unanswered < RAMP_WINDOW {` — sin traducir
- L532 (`drive`): `unanswered += 1` — sin traducir
- L545 (`drive`): `unanswered -= 1` — sin traducir
- L546 (`drive`): `live += 1` — sin traducir
- L549 (`drive`): `match step {` — sin traducir
- L550 (`drive`): `Step.Done | Step.Blocked => continue,` — sin traducir
- L551 (`drive`): `Step.Eof => report.judge(id, streams[id].io.rx.view_of(), want),` — sin traducir
- L552 (`drive`): `Step.Failed(error) => {` — sin traducir
- L554 (`drive`): `report.note("stream $id failed: $error")` — sin traducir
- L562 (`drive`): `report` — sin traducir
- L575 (`self_test`): `_ => fail Stop { message: "could not resolve localhost" },` — sin traducir
- L578 (`self_test`): `defer pool.release()` — sin traducir
- L587 (`self_test`): `defer handle.release()` — sin traducir
- L594 (`self_test`): `fault` — sin traducir
- L597 (`self_test`): `defer handle.shutdown()` — sin traducir
- L601 (`self_test`): `seen` — sin traducir
- L605 (`self_test`): `Stop { message } => message,` — sin traducir
- L608 (`self_test`): `stop.store(true, std.sync.Ordering.Release)` — sin traducir
- L609 (`self_test`): `(seen, fault, upstream.join_ok())` — sin traducir
- L617 (`self_test`): `line.push(" completed=${report.completed} errors=${report.errors} premature=${report.premature}")` — sin traducir
- L637 (`serve`): `http.BadUrl { .. } => fail Stop { message: "--upstream $given is not an http or https URL" },` — sin traducir
- L642 (`serve`): `_ => fail Stop { message: "could not resolve ${url.host}" },` — sin traducir
- L645 (`serve`): `defer pool.release()` — sin traducir
- L647 (`serve`): `defer handle.release()` — sin traducir
- L651 (`serve`): `0` — sin traducir
- L660 (`run`): `fail Stop { message: "--streams must be 1 to $MAX_STREAMS, got ${args.streams}" }` — sin traducir
- L669 (`run`): `} catch {` — sin traducir
- L671 (`run`): `Stop { message } => fail Stop { message },` — sin traducir
- L679 (`main`): `Stop { message } => {` — sin traducir
- L681 (`main`): `2` — sin traducir
- L688 (`test_cli`): `Cli {` — sin traducir
- L689 (`test_cli`): `self_test: false,` — sin traducir
- L690 (`test_cli`): `serve: false,` — sin traducir
- L691 (`test_cli`): `streams: 1024,` — sin traducir
- L692 (`test_cli`): `duration_ms,` — sin traducir
- L693 (`test_cli`): `interval_ms,` — sin traducir
- L694 (`test_cli`): `chunks,` — sin traducir
- L695 (`test_cli`): `workers: 0,` — sin traducir
- L696 (`test_cli`): `upstream: .None,` — sin traducir
- L697 (`test_cli`): `port: 8080,` — sin traducir
- L734 (`test_request`): `rx.push_str(raw)` — sin traducir
- L737 (`test_request`): `http.Parsed.Whole { req: wire } => {` — sin traducir
- L740 (`test_request`): `res` — sin traducir
- L742 (`test_request`): `_ => .None,` — sin traducir
