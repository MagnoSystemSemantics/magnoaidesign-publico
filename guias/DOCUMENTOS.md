# Documentos con datos

Facturas, tickets, reportes, contratos, constancias: una plantilla `.mgs`, un JSON y un comando. El documento crece con
los datos. Ejemplos completos en `ejemplos/documentos/`.

```bash
magnoaidesign pdf factura.mgs --datos factura.json -o factura.pdf
```

Para pedirlos desde otro sistema, ver [INTEGRAR.md](INTEGRAR.md).

## Qué conviene hacer aquí

| Área | Papeles que se repiten con datos distintos |
|---|---|
| Ventas | cotización, propuesta, contrato, orden de compra |
| Cobros | factura carta, estado de cuenta, recibo, aviso de pago |
| Personal | boleta de pago, constancia de trabajo, carta de oferta, carné |
| Educación | certificado, diploma, boleta de notas, constancia de matrícula |
| Operación | reporte mensual, inventario, orden de trabajo, acta de entrega, guía de envío |
| Publicidad | la misma pieza por sucursal, producto o precio; el mismo video con otro nombre |

`ejemplos/documentos/oficina.mgs` trae tres de estos en un solo archivo (cotización, estado de cuenta y constancia); `factura.mgs`, la factura de varias hojas.
`ejemplos/documentos/informe/` es el más completo: seis hojas con fotos a sangre, un recorte sobre el título, gráficas que salen de los datos y la tabla de fuentes.

**El ticket de la impresora térmica, no.** Un punto de venta le manda comandos directos (ESC/POS): sale más rápido, sin diálogo de impresión, y además corta el papel y
abre la gaveta. Un PDF no hace nada de eso. El tamaño `ticket80` sirve para la **copia**: mandarla por mensaje o guardarla.

## La hoja

```kdl
lienzo "carta"
```

También `"oficio"` (8.5×13), `"legal"` (8.5×14), `"a3"`, `"a4"` y `"a5"`; con `horizontal=#true` se acuestan. Un tamaño
propio va en píxeles a 96 por pulgada: `lienzo 816 1056`.

**Copia de un ticket:** `lienzo "ticket80"` o `"ticket58"` (o `lienzo 302 "auto"`) miden de alto lo que lleve el contenido, más
`margen=` abajo.

## Los datos

`{{campo}}` toma el valor del JSON, también anidado: `{{cliente.nombre}}`, `{{productos.0.precio}}`.
`datos-prueba "factura.json"` al principio de la plantilla la llena mientras se diseña; al llegar datos de verdad no se usa.

Los formatos van tras `|`, uno tras otro:

| Formato | Ejemplo | Sale |
|---|---|---|
| `moneda` | `{{total\|moneda}}` · `{{total\|moneda:$}}` | L 1,234.50 · $1,234.50 |
| `miles`, `decimales`, `porcentaje` | `{{n\|miles}}` · `{{n\|decimales:2}}` · `{{n\|porcentaje}}` | 1,235 · 1234.50 · 15 % |
| `letras` | `{{total\|letras:lempiras}}` | mil doscientos treinta y cuatro lempiras con 50/100 |
| `fecha` | `{{f\|fecha}}` · `{{f\|fecha:d de mes de aaaa}}` | 22/12/2026 · 22 de diciembre de 2026 |
| `mayusculas`, `minusculas` | `{{nombre\|mayusculas}}` | ANA |
| `defecto` | `{{rtn\|defecto:Consumidor final}}` | lo que se escriba, si el dato falta o viene vacío |
| `suma`, `cuenta` | `{{productos\|suma:importe\|moneda}}` · `{{productos\|cuenta}}` | sobre una lista |

La fecha llega como `2026-12-22` o `2026-12-22T16:42:00`; en el patrón valen `d dd m mm mes aa aaaa hh mi`.

**Si falta un dato** hay un aviso, con el nombre parecido si lo hay. Con `--estricto` no se escribe nada: así se usa en
producción. Una imagen con `src` vacío o una medida en 0 no son un error: esa capa no se dibuja.

**Escribe siempre `{{campo}}` entre comillas**, también en medidas: `ancho="{{avance}}"`, `visible="{{activo}}"`. Así ningún
dato puede cambiar la plantilla.

## Condiciones y repeticiones

```kdl
lienzo 400 400
datos-prueba "ejemplo.json"
si "{{descuento}}" { texto "Con descuento" }
si-no { texto "Precio normal" }
si "{{tipo}}" es="credito" { texto "A crédito" y=40 }
si "{{total}}" mayor=1000 { texto "Requiere firma" y=80 }

repetir "empleados" x=20 y=120 x-paso=180 y-paso=60 columnas=2 {
    texto "{{indice}}. {{.nombre}}" { fuente tamaño=18 }
}
```

`si` sin comparar pregunta si hay algo: vacío, 0, `false` y una lista vacía son «no». Se puede comparar con `es=`, `no-es=`,
`mayor=` y `menor=`. En `repetir` y `tabla`, el punto es el elemento: `{{.nombre}}`; sin punto es un dato general;
`{{indice}}` cuenta desde 1. Con `x-paso`, `y-paso` y `columnas` cada copia va en su casilla (carnés, etiquetas).

## Contenido que pasa de página

```kdl
lienzo "carta"
texto "Reporte" x=60 y=50 paginas="primera" { fuente tamaño=30 }
texto "Página {{pagina}} de {{paginas}}" x=756 y=1006 { fuente tamaño=11; alinear "derecha" }

flujo x=60 y=120 ancho=696 hasta=980 sigue=60 separacion=12 {
    texto "Resumen" con-siguiente=#true { fuente peso=700 tamaño=20 }
    texto "Un párrafo tan largo como haga falta." { fuente tamaño=14 interlineado=1.5 }
    espacio 20
    forma ancho=696 alto=200 color="#eef2f7"
    salto
    texto "Esto empieza en otra hoja." { fuente tamaño=14 }
}
```

- `flujo`: sus bloques van uno bajo otro. `hasta=` es hasta dónde se llena la hoja; `sigue=`, dónde empieza en las siguientes.
- Un texto se parte entre hojas sin dejar una línea sola. Lo demás va entero; para que varias cosas no se separen, un `grupo`.
- `con-siguiente=#true`: un título no se queda solo al pie.
- `espacio 20` y `salto`.
- Las capas de afuera salen en todas las hojas. Con `paginas=` se escoge: `"primera"`, `"resto"`, `"ultima"`, `"2"`, `"2-4"`.
- `pagina { … }` hace una hoja con lo suyo (una portada, unas condiciones); adentro puede llevar su `flujo`.

## Tablas

```kdl
lienzo "carta"
datos-prueba "factura.json"
tabla "productos" x=60 y=120 ancho=696 hasta=980 sigue=60 rayas="#f7f8fb" linea="#dde3ec" relleno=10 {
    encabezado color="#ffffff" fondo="#0b1f3a" { fuente "Lato" peso=700 tamaño=13 }
    cuerpo color="#1f2937" { fuente "Lato" tamaño=13 }
    columna "Descripción" "{{.descripcion}}"
    columna "Cant." "{{.cantidad}}" ancho=70 alinear="derecha"
    columna "Importe" "{{.importe|moneda}}" ancho=120 alinear="derecha" negrita=#true
    total "Subtotal" "{{productos|suma:importe|moneda}}"
    total "Total" "{{total|moneda}}" fuerte=#true color="#ffffff" fondo="#0b1f3a"
    vacia "No hay productos"
}
```

Sola o dentro de un `flujo`. Repite el encabezado en cada hoja, no parte una fila y mantiene juntos los totales. Las columnas sin
`ancho=` se reparten lo que sobra. Sin lista, las filas se escriben: `fila "Café" "2" "L 90.00"`. Más opciones: `relleno-alto=`,
`grosor=`, `centrado=#true`, `sin-encabezado=#true`; en `columna`, `color=`.

## Códigos

```kdl
lienzo 400 400
qr "https://ejemplo.hn/v/123" x=20 y=20 tamaño=160
barras "TK-00418" x=20 y=220 ancho=240 alto=70
barras "740123456789" tipo="ean13" x=20 y=310 ancho=190 alto=70 { fuente "Lato" tamaño=13 }
```

El QR lleva 4 módulos de margen (`margen=`), que es lo que piden los lectores; quítalo solo si ya hay blanco alrededor.
`correccion=` L, M, Q o H. Las barras son `code128`, `ean13` o `upca`; en las dos últimas se calcula o se revisa el dígito de control.

## Texto

`subrayado=#true` y `tachado=#true` en `texto`.

## Archivo legal y factura electrónica

```bash
magnoaidesign pdf factura.mgs --datos factura.json --titulo "Factura 123" --estandar pdf/a-3b --adjuntar factura.xml -o factura.pdf
```

`--estandar` acepta `pdf/a-2b`, `pdf/a-2u`, `pdf/a-3b`, `pdf/a-3u` y `pdf/a-4`. El motor comprueba la norma al escribir y, si algo no la
cumple, dice qué y no entrega el archivo. `--adjuntar` mete archivos dentro del PDF (con PDF/A, solo en `a-3b` y `a-3u`).

## Para que salga bien

- Una palabra en negrita o cursiva va en su propio `texto`, aparte del párrafo.
- Una imagen o un código junto a la tabla va como capa aparte, puesta sobre la hoja con `x` y `y`.
- Un video se entrega en MP4 o WebM; en el PDF pon una `imagen` de él.
- Si te piden PDF accesible con etiquetas (PDF/UA), pásalo al final por una herramienta de accesibilidad.
