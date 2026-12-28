# Herramientas para PDF y documentos con datos

Usa esta guía cuando vas a crear **facturas, diplomas, constancias, reportes, catálogos, cotizaciones, recibos o lotes de PDFs desde JSON**. Trae toda la sintaxis y comandos de documentos, sin mezclar herramientas de animación ni de video.

> **Lectura opcional según el caso** (ábrelos solo si tu documento los necesita):
> - [`DOCUMENTOS.md`](DOCUMENTOS.md) — ejemplos paso a paso de facturas multipágina, tablas, gráficas y recibos.
> - [`INTEGRAR.md`](INTEGRAR.md) — si vas a generar PDFs desde tu sistema (Node, Python, PHP) con `magnoaidesign servir` o CLI.
> - [`DISENO.md`](DISENO.md) — si el documento lleva efectos gráficos avanzados o también lo exportarás como SVG.
> - [`REGLAS.md`](REGLAS.md) — reglas de diseño, contraste, márgenes y redacción.

---

## 1. Base y tamaños de hoja

Un documento `.mgs` se exporta como **PDF vectorial** con texto real buscable, fuentes incrustadas y cada imagen guardada una sola vez aunque aparezca en decenas de páginas.

```kdl
lienzo "carta" fondo="#ffffff"
parametros empresa="Taller Ejemplo" fecha="2026-12-28"

texto "encabezado" "{{empresa}}" x=56 y=48 {
    fuente "Montserrat" peso=700 tamaño=22
    color "#000026"
}
```

- **Hojas integradas:** `"carta"`, `"oficio"` (8.5×13), `"legal"` (8.5×14), `"a3"`, `"a4"`, `"a5"`, `"ticket80"` (copia digital de 80 mm), `"ticket58"`, o ancho fijo con alto `"auto"`.
- **Orientación:** añade `horizontal=#true` para apaisar la hoja.
- **Márgenes de ticket:** `margen=16`.

## 2. Capas para documentos

Propiedades comunes: `x`, `y`, `ancho`, `alto`, `escala`, `rotacion`, `opacidad`, `visible`, `mezcla`, `paginas` (`todas`, `primera`, `resto`, `ultima`, `"2"`, `"2-4"`) y `con-siguiente` (mantiene un bloque unido al siguiente dentro de un `flujo`).

| Capa | Uso y propiedades |
|---|---|
| `texto "id" "contenido"` | `ancho`, `alto`, `ajustar` (`#true` o `"palabras"`), `subrayado`, `tachado`. Hijos: `fuente` (`peso`, `tamaño`, `cursiva`, `interlineado`, `espaciado`), `color`, `alinear` (`izquierda`, `centro`, `derecha`), `sombra`, `contorno`, `trazo`. |
| `imagen "id"` | `src` (PNG, JPG, WebP o `data:image/jpeg;base64,…`), `ancho`, `alto`. Hijos: `recorte`, `quitar-fondo`, `ajuste`. |
| `forma "id" tipo=` | `rect` (`radio=`), `circulo`, `elipse`, `linea` (`x2= y2=`), `poligono`, `trazo`, `ruta` (`d=`). Con `color`, `borde`, `grosor`, `degradado`. |
| `qr "texto"` | Código QR vectorial: `tamaño`, `color`, `fondo`, `correccion` (`L`, `M`, `Q`, `H`), `margen` (4). |
| `barras "número"` | Código de barras vectorial: `tipo` (`code128`, `ean13`, `upca`), `ancho`, `alto`, `color`, `texto`, hijo `fuente`. |
| `grupo "id"` · `incluir "archivo"` | Agrupa capas o trae logos/elementos `.mgs` o `.svg`. |

## 3. Flujo multipágina, tablas y datos

| Nodo | Propiedades y contenido |
|---|---|
| `flujo` | `x`, `y`, `ancho`, `hasta`, `sigue`, `separacion`. Coloca bloques uno debajo del otro y crea páginas nuevas al llegar a `hasta`. Adentro: capas, `tabla`, `espacio 20`, `salto`. |
| `pagina { }` | Define una hoja explícita con su propio contenido. |
| `tabla "lista"` | `x`, `y`, `ancho`, `hasta`, `sigue`, `relleno` (8), `relleno-alto` (6), `rayas`, `linea`, `grosor` (1), `centrado` (`#false`), `sin-encabezado` (`#false`). |
| `encabezado` · `cuerpo` | `color`, `fondo`; adentro `fuente`. |
| `columna "Título" "{{.campo}}"` | `ancho`, `alinear`, `negrita`, `color`. |
| `fila "a" "b"` · `total "Nombre" "Valor"` · `vacia "Texto"` | Filas fijas, fila de total (`fuerte`, `color`, `fondo`) o mensaje cuando la lista está vacía. |
| `parametros campo="valor"` | Valores por defecto de la plantilla. |
| `datos-prueba "datos.json"` | Archivo JSON de prueba usado mientras diseñas. |
| `si "{{campo}}" { }` · `si-no { }` | Condicionales (`es`, `no-es`, `mayor`, `menor`). |
| `repetir "lista" { }` | Repite bloques por cada elemento con `x-paso`, `y-paso`, `columnas`. |

### Cuentas, formatos y variables automáticas

- Cuentas dentro de comillas: `"{{= precio * cantidad | moneda }}"`.
- Formatos tras `|`: `moneda`, `miles`, `decimales`, `porcentaje`, `letras`, `fecha`, `mayusculas`, `minusculas`, `defecto`, `suma`, `cuenta`.
- Variables automáticas de paginación: `{{pagina}}`, `{{paginas}}` e `{{indice}}`.
- Los efectos visuales sobre capas se rasterizan a **300 dpi** en el PDF, manteniendo el texto real seleccionable.

## 4. Comandos para PDF y lotes

| Comando | Para qué sirve |
|---|---|
| `magnoaidesign pdf documento.mgs -o salida.pdf` | Genera un PDF vectorial listo para imprimir o enviar. |
| `magnoaidesign pdf diploma.mgs --datos lista.json -o lote.pdf` | Genera un solo PDF con una página por cada registro del JSON (`--dato clave="valor"` agrega datos fijos). |
| `magnoaidesign pdf factura.mgs --datos datos.json --estricto -o factura.pdf` | Valida que todos los datos existan y quepan sin desbordar antes de escribir el PDF. |
| `magnoaidesign pdf factura.mgs --estandar pdf/a-2b -o archivo.pdf` | Exporta en formato de archivo a largo plazo PDF/A-2b. |
| `magnoaidesign validar documento.mgs` | Revisa sintaxis, fuentes y campos antes de generar. |
| `magnoaidesign alinear documento.mgs` | Verifica alineación real de bordes, columnas y márgenes. |
| `magnoaidesign servir plantillas/` | Levanta servicio HTTP local (`http://127.0.0.1:7790/pdf/NOMBRE`) para generar PDFs desde cualquier sistema. |
