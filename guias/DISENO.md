# Herramientas para diseño gráfico (PNG, JPG, WebP y SVG)

Usa esta guía cuando vas a crear **carteles, portadas, posts, anuncios, ilustraciones o gráficos vectoriales editables (SVG)**. Trae toda la sintaxis y comandos necesarios para piezas fijas, sin mezclar herramientas de PDF ni de video.

> **Lectura opcional según el caso** (ábrelos solo si tu pieza los necesita):
> - [`REGLAS.md`](REGLAS.md) — si eliges composición, paleta, fotos nuevas con azar real o redacción.
> - [`EFECTOS.md`](EFECTOS.md) — si aplicas efectos avanzados en detalle (semitono, pintura, puntos, luz o tela).
> - [`PDF.md`](PDF.md) — si también exportarás esta pieza como documento PDF o con listas de datos.
> - [`VIDEO.md`](VIDEO.md) — si después animarás esta pieza a MP4, WebM o GIF.

---

## 1. Base de un archivo `.mgs`

- **Declarativo (KDL v2):** describes qué hay en el lienzo; el último nodo queda encima.
- **Unidades:** píxeles por defecto. **Colores:** `"#rrggbb"` o `"#rrggbbaa"`. **Sí/no:** `#true` y `#false`. **Notas:** `// así`.

```kdl
// Cartel vertical
lienzo 1080 1350 fondo="#000026"

imagen "foto" src="assets/foto.jpg" x=64 y=160 ancho=952 {
    ajuste brillo=1.06 contraste=1.10 saturacion=1.08
}

forma "banda" tipo="rect" x=64 y=960 ancho=952 alto=180 color="#E59824"

texto "titulo" "Feria del Café" x=96 y=996 {
    fuente "Montserrat" peso=700 tamaño=76 espaciado=-0.01
    color "#000026"
    alinear "izquierda"
}
```

## 2. Capas y propiedades de diseño fijo

Propiedades comunes a todas las capas: `x` (0), `y` (0), `ancho`, `alto`, `escala` (1), `escala-x` (1), `escala-y` (1), `rotacion` (grados), `sesgo-x` (inclinación), `opacidad` (0–1), `visible` (`#true`), `bloqueada` (`#false`), `mezcla` (`normal`, `multiplicar`, `pantalla`, `superponer`, `oscurecer`, `aclarar`).

| Capa | Uso y propiedades |
|---|---|
| `lienzo ancho alto` | Tamaño en píxeles y `fondo="#rrggbb"` (obligatorio, primero). |
| `imagen "id"` | `src` (PNG, JPG, WebP), `ancho`, `alto`. Hijos propios: `recorte x= y= ancho= alto=`, `quitar-fondo tolerancia=0.12`. |
| `texto "id" "contenido"` | `ancho`, `alto`, `ajustar` (`#true` achica la línea; `"palabras"` salta sin partir palabras), `subrayado`, `tachado`. |
| `forma "id" tipo=` | `rect` (`radio=`), `circulo`, `elipse`, `linea` (`x2= y2=`), `poligono` / `trazo` (`puntos="x,y x,y"`), `ruta` (`d="M… Z"`, `regla="nocero"` o `"parimpar"`), `estrella` (`puntas=5 interior=0.5`), `mancha` (`irregular=0.3 puas=0 gotas=0 semilla=1`), `pincelada`, `pelos`. Todas llevan `color`, `borde`, `grosor`, `remate` (`recto`, `redondo`, `cuadrado`, `chaflan`), `degradado="#a #b"` con `angulo=90`. |
| `grupo "id"` | Agrupa capas; acepta `pivote="x,y"` y `mascara { … }` para recortar sus hijos con una forma o texto. |
| `incluir "archivo"` | Trae otro `.mgs` o un `.svg` (como íconos de `biblioteca/svg`), con `x`, `y`, `escala`, `rotacion`, `opacidad` y `mascara { }`. |

### Opciones de `texto`

| Hijo | Propiedades |
|---|---|
| `fuente "familia"` | `peso` (100–900), `tamaño` (32), `cursiva` (`#false`), `interlineado` (1.2), `espaciado` (0), `estirar` (1–3). |
| `color "#…"` · `alinear "…"` | Color de tinta · `izquierda`, `centro`, `derecha`. |
| `sombra` | `x` (0), `y` (4), `desenfoque` (8), `color` (`#00000080`). |
| `contorno` · `trazo` | `color`, `grosor` (4 y 1; hasta 40). |
| `curva` | `radio` (desde 10; negativo curva por abajo). |

## 3. Efectos para imágenes y composiciones fijas

| Efecto | Propiedades |
|---|---|
| `ajuste` | `brillo` (1), `contraste` (1), `saturacion` (1), `sombras` (1), `calidez` (−1 a 1). |
| `filtro "nombre"` | `bn`, `sepia`, `invertir`, `duotono` (`sombra`, `luz`), `un-color` (`color`, `parecido=0.15`). |
| `desenfoque` · `grano` | `radio` (4) · `cantidad` (0.1). |
| `resplandor` | `radio` (18), `intensidad` (1). |
| `semitono` | `tamaño` (8), `angulo` (45). Colócalo antes de `duotono` para sacar los puntos en dos tintas. |
| `puntos` | `paso` (12), `tamaño` (1), `color`, `luz` (`#false`), `relieve` (0.2), `malla` (`#false`). |
| `pintura` | `deformar` (6), `escala` (40), `variacion` (0.25), `cerdas` (0), `angulo` (0), `borde` (0.3), `semilla` (1). |
| `transparentar "claro"` / `"oscuro"` | `desde` (0.06), `hasta` (0.9 / 0.35), `color` (tiñe lo que queda con una tinta). |
| `cuadritos` | `tamaño` (8), `junta` (0), `lejos` (0 para mosaico quieto), `semilla` (1). |
| `iluminar` | `x` (0.5), `y` (0.3), `luz` (1), `ambiente` (0.45), `brillo` (1), `color` (`#fff5e0`), `relieve` (1), `alcance` (1). |
| `recorte` · `quitar-fondo` | `x`, `y`, `ancho`, `alto` · `tolerancia` (0.12). Exclusivos de `imagen`. |

## 4. Varias piezas, parámetros y repeticiones

- `parametros marca="Ejemplo"` define variables usadas como `"{{marca}}"`.
- `pieza "post" { … }` y `pieza "historia" { … }` guardan varios formatos en un mismo `.mgs` (se exporta una sola con `--pieza post`).
- `repetir 12 { … }` duplica elementos con cuentas `"{{= i * 40 }}"` (`i` de `0` a `n-1`), `x-paso`, `y-paso` y `columnas`.
- `si "{{campo}}" { … }` y `si-no { … }` activan capas según condición (`es`, `no-es`, `mayor`, `menor`).

## 5. Comandos para diseño gráfico

| Comando | Para qué sirve |
|---|---|
| `magnoaidesign render pieza.mgs -o pieza.png` | Exporta imagen fija (PNG, JPG o WebP). |
| `magnoaidesign svg pieza.mgs -o pieza.svg` | Exporta SVG editable para Figma, Inkscape, Illustrator o Affinity (`--incrustar-fuentes` incrusta las fuentes; efectos de píxel y texto curvo entran al doble de resolución). |
| `magnoaidesign validar pieza.mgs` | Comprueba sintaxis, fuentes e imágenes antes de dibujar. |
| `magnoaidesign alinear pieza.mgs` | Revisa márgenes, bordes y centros reales de tinta y avisa lo que está «casi» alineado. |
| `magnoaidesign azar listas.txt` | Sortea una opción de cada lista (20+ opciones nuevas por lista) usando reloj de cuarzo y azar del sistema (`--otra` vuelve a sortear). |
| `magnoaidesign calcar foto.png -o trazos.svg` | Pasa una imagen a trazos vectoriales. |
| `magnoaidesign traer icono.svg` | Convierte un SVG en capas `.mgs` editables. |
| `magnoaidesign vigilar pieza.mgs` | Recarga la vista previa cada vez que guardas el archivo. |
