# Integrar `magnoaidesign` en un sistema

Un solo programa, sin navegador ni LibreOffice ni base de datos. Hay dos maneras de usarlo.

## 1. Como servicio (lo recomendado)

```bash
magnoaidesign servir plantillas/
```

Atiende en `http://127.0.0.1:7790`. Las plantillas son los `.mgs` de la carpeta; un cambio en una se ve en el siguiente pedido.

| Pedido | Entrega |
|---|---|
| `POST /pdf/factura` | el PDF, con los datos del cuerpo (JSON). Una lista hace todos los registros en un solo PDF |
| `POST /png/ticket?escala=2&pagina=1` | una hoja como imagen |
| `POST /svg/etiqueta?fuentes=1` | una hoja en SVG |
| `GET /pdf/factura` | la plantilla con sus datos de prueba |
| `GET /plantillas` · `GET /salud` | qué hay · si está vivo |

En `/pdf` valen `titulo=`, `autor=` y `estandar=pdf/a-2b`. Con **`estricto=1`**, si falta un dato o algo no cupo responde 422 y dice qué,
en vez de entregar un documento incompleto. Las respuestas llevan `X-Paginas` y `X-Avisos`.

**Node**

```js
const r = await fetch('http://127.0.0.1:7790/pdf/factura?estricto=1', { method: 'POST', body: JSON.stringify(factura) });
if (!r.ok) throw new Error(JSON.stringify(await r.json()));
const pdf = Buffer.from(await r.arrayBuffer());
```

**Python**

```python
import json, urllib.request
pedido = urllib.request.Request('http://127.0.0.1:7790/pdf/factura?estricto=1', json.dumps(factura).encode())
pdf = urllib.request.urlopen(pedido).read()
```

**PHP**

```php
$pdf = file_get_contents('http://127.0.0.1:7790/pdf/factura?estricto=1', false, stream_context_create(
    ['http' => ['method' => 'POST', 'header' => 'Content-Type: application/json', 'content' => json_encode($factura)]]));
```

**Fotos y firmas** pueden ir dentro del JSON (`"foto": "data:image/jpeg;base64,…"` con `imagen src="{{foto}}"`). No se escriben en el
disco y se borran de la memoria al terminar el pedido.

### Seguridad

- Solo escucha en la misma máquina. Para atender a otras hace falta `--direccion 0.0.0.0` **y** una clave en la variable
  `MAGNO_CLAVE`; el que pide manda `Authorization: Bearer LA-CLAVE`. No trae HTTPS: fuera de una red de confianza, ponlo detrás de nginx o Caddy.
- No lee nada fuera de la carpeta de plantillas, venga lo que venga en los datos.
- La salida del programa dice qué se pidió y cuánto tardó, nunca los datos.
- Las plantillas son código de confianza: que no las suba cualquiera.

### Dejarlo siempre encendido (systemd)

```ini
[Service]
ExecStart=/usr/local/bin/magnoaidesign servir /srv/plantillas
Restart=always
DynamicUser=yes
ProtectSystem=strict
PrivateTmp=yes

[Install]
WantedBy=multi-user.target
```

Opciones: `--puerto`, `--hilos` (por defecto, uno por núcleo) y `--maximo-mb` (20).

## 2. Como comando

```bash
echo '{"nombre": "Ana"}' | magnoaidesign --sin-interfaz pdf carta.mgs --datos - --estricto -o - > carta.pdf
```

`-` es la entrada o la salida estándar. Termina en 0 si salió bien; los avisos y errores van por la salida de errores, con línea y columna.
En un servidor usa `--sin-interfaz` (o `MAGNO_SIN_INTERFAZ=1`).

## Cuánto tarda

Medido el 22 de diciembre de 2026 en una PC de 4 núcleos, con una factura equivalente en cada herramienta (misma tabla y mismos datos; el
diseño no es idéntico). Se puede repetir; en otra máquina los números cambian.

| Un documento, arrancando el programa | 9 líneas | 70 líneas | Memoria |
|---|---|---|---|
| magnoaidesign | 51 ms | 64 ms | 14 MB |
| Typst 0.15.1 | 169 ms | 217 ms | 33 MB |
| Chrome (`--print-to-pdf`) | 1027 ms | 1121 ms | 224 MB |

| Ya encendido, 8 pedidos a la vez | 9 líneas | 70 líneas | Memoria |
|---|---|---|---|
| `magnoaidesign servir` | 149 por segundo | 72 por segundo | 23 MB |
| Chrome con Puppeteer | 13.5 por segundo | 3.1 por segundo | 870 MB (suma de sus procesos, que comparten una parte) |

Tras 6000 facturas seguidas la memoria del servicio no creció. Chrome entiende cualquier página web; esto no: se paga con escribir la plantilla en `.mgs`.
