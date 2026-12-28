# Herramientas para video, animación, audio y 3D

Usa esta guía cuando vas a crear **videos MP4, WebM o GIF animados, reels, explicativos, motion graphics, audio o escenas 3D**. Trae toda la sintaxis y comandos de movimiento y sonido, sin mezclar herramientas de PDF ni de documentos.

> **Lectura opcional según el caso** (ábrelos solo si tu video los necesita):
> - [`ANIMACION.md`](ANIMACION.md) — los 12 principios de movimiento con recetas listas en `.mgs`.
> - [`EFECTOS.md`](EFECTOS.md) — recetas detalladas de luz, puntos en volumen, tela ondeando, cuadritos y pintura.
> - [`REGLAS.md`](REGLAS.md) — reglas de ritmo, tiempo de lectura, audio, narración y diseño.
> - [`DISENO.md`](DISENO.md) — si además exportarás una portada fija (PNG) o SVG de la misma pieza.

---

## 1. Base de un video `.mgs`

- **Tiempo:** sufijo `"2s"`, `"500ms"` o número de cuadro (`120`).
- **Requiere `ffmpeg`** instalado para exportar MP4 y WebM.

```kdl
lienzo 1080 1920 duracion="8s" fps=30 fondo="#000026"

audio "musica.mp3" volumen=0.7 entrada="0.4s" salida="1s"

texto "titular" "Diseño con código" x=540 y=720 {
    fuente "Montserrat" peso=700 tamaño=84
    color "#ffffff"
    alinear "centro"
    entra "sube" en="0.3s" dura="0.5s" curva="0.1 0.45 0.4 1"
}
```

## 2. Capas para video y movimiento

Propiedades animables en todas las capas: `x`, `y`, `ancho`, `alto`, `escala`, `escala-x`, `escala-y`, `rotacion`, `voltear` (giro 3D tipo tarjeta), `sesgo-x`, `opacidad`, `recorte-inicio` (0), `recorte-fin` (1), `recorte-desfase` (0), `ciclo`, `desfase`, `mezcla`.

| Capa | Propiedades y uso |
|---|---|
| `lienzo ancho alto` | `duracion`, `fps` (30), `fondo`, `desenfoque-movimiento`. |
| `video "id" src="clip.mp4"` | `ancho`, `alto`, `desde` (0), `inicio` (0), `dura`, `velocidad` (1), `vaiven`. Hijo `tramo desde= hasta= velocidad=`. |
| `imagen "id" src=` | Imagen fija o secuencia de cuadros (`src="giro/%03d.png" cuadros=48 fps=24`), `recorte`, `quitar-fondo`. |
| `texto "id" "contenido"` | `fuente`, `color`, `alinear`, `sombra`, `contorno`, `curva`, `contar` (contador animado `desde= hasta= inicio= fin=`), `escalonar` (`por="letra"` / `"palabra"` / `"linea"`, `inicio`, `cada`, `dura`, `sube`). |
| `forma "id" tipo=` | `rect`, `circulo`, `elipse`, `linea`, `poligono`, `trazo`, `ruta`, `estrella`, `mancha`, `pincelada`, `pelos`. |
| `grupo "id"` | Agrupa toda una escena para moverla junta; hijos `mascara { }`, `cascada`, `camara`. |
| `incluir "archivo"` | Trae `.mgs`, `.svg` o animaciones **Lottie `.json`**. |
| `escena3d` | Objetos 3D con luz, perspectiva, cámara y niebla (`ancho`, `alto`, `giro-x`, `giro-y`, `giro-z`, `distancia`, `campo`, `mojado`, `resplandor`). |

## 3. Movimiento, transiciones y cámara

| Nodo | Propiedades |
|---|---|
| `clave tiempo` | `x`, `y`, `ancho`, `alto`, `escala`, `escala-x`, `escala-y`, `rotacion`, `opacidad`, `voltear`, `recorte-inicio`, `recorte-fin`, `recorte-desfase`, `curva` (`lineal`). |
| `animar propiedad` | `desde`, `hasta`, `inicio` (0), `fin`, `curva`. |
| `pista` | Delimita cuándo existe la capa: `desde` (0), `hasta` (el final). |
| `entra "tipo"` · `sale "tipo"` | `en`, `dura` (0.5 s / 0.35 s), `distancia` (48), `curva`. |
| `cascada "tipo"` | Anima los hijos de un `grupo` en secuencia: `en` (0), `cada` (0.08 s), `dura` (0.5 s), `distancia` (48), `al-reves` (`#false`), `curva`. |
| `seguir` | Recorre una ruta SVG: `d`, `inicio` (0), `fin`, `orientar` (`#false`), `curva`. |
| `camara` (dentro de `grupo`) | `mira="x,y"`, `aumento`, `giro`, `curva`, o varios `clave "2s" mira= aumento=`. |

**Curvas disponibles:** `lineal`, `suave`, `entrada`, `salida`, `rebote`, `salto`, `resorte` o cuatro números Bézier `"x1 y1 x2 y2"`.

### Efectos animados

| Efecto | Propiedades principales |
|---|---|
| `trazar` | Dibuja el contorno poco a poco: `inicio`, `fin`, `curva`. |
| `revelar "tipo"` | `derecha`, `izquierda`, `arriba`, `abajo`, `circulo`, `reloj`, `persianas`, `mancha` (`tamaño`, `suave`, `inicio`, `fin`, `desarmar`). |
| `cuadritos` | Arma o desarma la capa en mosaico volando (`tamaño`, `junta`, `lejos`, `desde-x`, `desde-y`, `gastado`, `viento`, `inicio`, `fin`, `desarmar`). |
| `onda` | Ondea como tela (`altura`, `largo`, `velocidad`, `sombra`, `fija`). |
| `iluminar` | Luz que recorre el volumen de una imagen (`x`, `y`, `luz`, `ambiente`, `brillo`, `color`, `relieve`, `alcance`, hijos `clave`). |
| `puntos` | Capa hecha de puntos con volumen y giro (`paso`, `tamaño`, `color`, `luz`, `relieve`, `malla`, `giro`, `giro-final`, `inicio`, `fin`). |

## 4. Escena 3D (`escena3d`)

| Nodo hijo | Propiedades |
|---|---|
| `luz` | `dir="x y z"`, `ambiente` (0.35). |
| `camara` | `pos`, `mira`, `curva`; adentro `clave tiempo pos= mira=`. |
| `niebla` · `foco` | `niebla color= desde= hasta=` · `foco pos= color= alcance= fuerza=` (animable con `clave`). |
| `girar x` / `y` / `z` | `desde`, `hasta`, `inicio`, `fin`, `curva`. |
| `caja`, `esfera`, `cilindro`, `plano`, `torno` | `pos`, `tam`, `giro`, `color`, `brillo`, `barniz`, `textura`, `pivote`, `vaiven`, `ventanas`, `perfil`, `clave`. |
| `conjunto "nombre"` | Agrupa piezas 3D con `pos`, `giro`, `escala` y `clave`. |

## 5. Audio, subtítulos y percusión

| Nodo | Propiedades |
|---|---|
| `audio "archivo"` | `volumen` (1), `desde`, `inicio`, `dura`, `entrada`, `salida`, `atenuar`, `voz` (`#false`), `solo-voz` (`#false`). |
| `subtitulos "archivo"` | `x`, `y`, `ancho`, `palabras`, `desde`, `mayusculas`, `sin-entrada`; adentro los hijos de `texto`. |
| `percusion` | `bpm`, `compases`, `pasos` (16), `swing`, `volumen`, `desde`, `salida`, `atenuar`, con pistas (`bombo`, `caja`, `hihat`, `bajo`, `muestra "archivo.wav"`, etc.). |
| `toque "sonido"` | Dispara un sonido en segundos exactos: `en="2.1s 5.4s"`. |

## 6. Comandos para video

| Comando | Para qué sirve |
|---|---|
| `magnoaidesign render video.mgs -o video.mp4` | Exporta video (MP4, WebM o GIF). |
| `magnoaidesign linea-tiempo video.mgs` | Revisa sin dibujar qué entra en cada segundo, qué se tapa, qué sale del lienzo y si da tiempo a leerlo. |
| `magnoaidesign validar video.mgs` | Comprueba sintaxis, fuentes y archivos antes de renderizar. |
| `magnoaidesign alinear video.mgs` | Comprueba alineación de bordes y objetos 3D por eje (`-t "2s"` revisa un instante exacto). |
| `magnoaidesign tomar-frame video.mgs -t "2.5s" -o cuadro.png` | Saca un cuadro específico para revisar composición. |
| `magnoaidesign vigilar video.mgs` | Actualiza la vista previa al guardar. |
