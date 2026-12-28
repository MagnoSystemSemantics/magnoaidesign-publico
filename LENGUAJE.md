# MagnoScript — Lenguaje de diseño

> Cada proyecto de MagnoAiDesign **es un archivo de código** (`.mgs`). `magnoaidesign` lo lee, lo dibuja y lo exporta. Lo puedes escribir a mano o con tu IA, y luego revisarlo o retocarlo.
>
> **Guías enfocadas por tipo de pieza (elige solo la que necesitas):**
> - [Diseño gráfico (PNG, JPG, WebP y SVG)](guias/DISENO.md)
> - [PDF y documentos con datos](guias/PDF.md)
> - [Video, animación, audio y 3D](guias/VIDEO.md)
>
> **Elige solo la guía de herramientas que corresponde a tu pieza** (cada una incluye todo lo necesario para su formato y te indica qué otras guías son opcionales):
> - **Diseño gráfico (PNG, JPG, WebP, SVG):** [guias/DISENO.md](guias/DISENO.md)
> - **PDF y documentos con datos:** [guias/PDF.md](guias/PDF.md)
> - **Video, animación, audio y 3D (MP4, WebM, GIF):** [guias/VIDEO.md](guias/VIDEO.md)
>
> **Guías enfocadas por tipo de pieza** (lee solo la que corresponde a tu trabajo): [Diseño gráfico](guias/DISENO.md) · [PDF y documentos](guias/PDF.md) · [Video y animación](guias/VIDEO.md).

## 1. Ideas base

- **Declarativo:** describes *qué hay* en el lienzo, no los pasos para dibujarlo.
- **Sintaxis KDL v2:** no inventamos un parser. Usamos KDL (crate `kdl` de Rust), que es legible y **conserva comentarios y formato** cuando el programa reescribe el archivo.
- **Un archivo = un diseño.** El orden de los nodos es el orden de las capas (el último queda encima).
- **Nombres en español**, cortos y en minúsculas.
- **Unidades:** píxeles por defecto. Tiempo con sufijo (`"2s"`, `"500ms"`) o número de frame (`120`).
- **Colores:** `"#rrggbb"`; con dos cifras más, qué tan opaco: `"#00000080"`.
- **Sí y no:** `#true` y `#false`. **Notas:** `// así`.

Todo lo que existe, con sus valores de fábrica, está al final: [Todo, en una lista](#9-todo-en-una-lista).

## 2. Imagen

```kdl
// Post vertical para historia
lienzo 1080 1920 fondo="#101018"

imagen "foto" src="assets/playa.jpg" x=0 y=0 ancho=1080 {
    ajuste brillo=1.1 contraste=1.05 saturacion=1.2
    quitar-fondo
}

forma "banda" tipo="rect" x=0 y=1500 ancho=1080 alto=260 color="#000000" opacidad=0.6

texto "titulo" "Verano 2026" x=540 y=300 {
    fuente "Inter" peso=800 tamaño=96
    color "#ffffff"
    alinear "centro"
    sombra x=0 y=4 desenfoque=12 color="#00000080"
}

grupo "logo" x=900 y=1800 escala=0.5 {
    imagen src="assets/logo.png"
}
```

### Nodos

| Nodo | Uso |
|---|---|
| `lienzo ancho alto` | Tamaño y fondo del diseño (obligatorio, primero) |
| `imagen "id"` | Imagen desde `src` (PNG, JPG, WebP). Una secuencia de cuadros: `src="giro/%03d.png" cuadros=48 fps=24` |
| `texto "id" "contenido"` | Texto con hijos `fuente`, `color`, `alinear`, `sombra`, `borde`. Con `ancho=` parte las líneas; con `ancho=960 ajustar=#true` no parte: achica la letra hasta que la línea quepa (titulares de largo variable). Con `ajustar="palabras"` sí parte, pero nunca una palabra por la mitad: si la más larga no cabe, achica la letra; y con `alto=`, hasta que todo quepa en esa caja |
| `forma "id" tipo=` | `rect` (`radio=`), `circulo`/`elipse`, `linea` (`x2= y2=`), `poligono` y `trazo` (`puntos="x,y x,y …"`; el trazo es una línea abierta), `ruta` (`d="M… C… Z"`, datos de ruta SVG con curvas; `regla="parimpar"` deja huecos donde la ruta se cruza; `"nocero"`, lo normal). Todas llevan `color=`, `borde=` y `grosor=`. `remate=` es cómo terminan las líneas: `recto`, `redondo` o `cuadrado`; con dos palabras, las puntas y las esquinas: `remate="recto redondo"` (en las esquinas, `chaflan` las corta) |
| `forma tipo="pincelada"` | **Pincel de pelos**: `puntos="x,y x,y …"` (recorrido, suavizado), `grosor=` (ancho del pincel), `color=`, `pelos=` (por defecto ≈ 2×grosor), `carga=` 0–1 (cuánta pintura trae: baja = pincel seco, los pelos de los lados se agotan antes), `variacion=` (tono de cada pelo), `punta=` 0–1 (cada pelo se afila hasta terminar en punta; con `pelos=1` es una brizna de pasto u hoja lanceolada: `grosor` pasa a ser el ancho del pelo), `semilla=`. Cada pelo es una línea mínima con su color, largo y desvío; se exporta a SVG/PDF como líneas. Con **un solo punto** es una gota: el mismo pincel apretado, que salpica en todas direcciones |
| `forma tipo="pelos"` | **Región rellena de pelos. Regla: el relleno liso siempre existe y los pelos lo cubren TODO** (un solo elemento: `degradado=`/`base=`/`color=` es el liso, los pelos nacen de sus píxeles; no se repite el contorno en dos formas). `claros=`/`claros2=` añaden una segunda tanda de pelos más cortos y finos. `punta=0` hace toques redondos y blandos (nubes, gouache) en vez de pelos afilados; `dispersion=` grados alrededor de `viento` (180 = cualquier dirección); `tono-angulo=` grados: cada toque toma su tono de `color` a `color2` según dónde está en esa dirección; `liso=#false` para otra pasada sin repetir el relleno. **Región rellena de pelos** (en vez de relleno liso con borde limpio): `puntos="x,y x,y x,y …"` (contorno), `color=` y `color2=` (cada pelo toma un tono entre ambos), `largo=` (30), `grosor=` (2), `viento=` grados (−74 = arriba y a la derecha), `densidad=` px² por pelo, **la base de cada pelo es un píxel que cubre la forma** (nacen solo dentro del contorno; el último pelo arranca en el borde y sube, así el borde es difuso y no una línea), `desborde=` px (0 por defecto: déjalo en 0 salvo que quieras puntas sueltas), `suave=` 0–1 (opacidad variable por pelo: más difuso), `matiz=` grados (9 por defecto; cada pelo gira su color ±`matiz`°, hacia el amarillo y hacia el azul en los verdes: la paleta «micro» de un mismo color; también existe en `pincelada`, 0 por defecto), `base=` color (rellena la región con relleno liso debajo), `variacion=`, `semilla=`. Con `desenfoque radio=0.6` como hijo, aún más difuso. Los pelos de abajo tapan a los de arriba. Para una loma: el relleno liso llega hasta el contorno y la franja de `pelos` nace dentro de él |
| `forma tipo="mancha"` | Mancha orgánica de contorno irregular: `irregular=` 0–1, `puas=` (salpicadura con puntas), `gotas=` (gotitas sueltas), `semilla=` |
| `incluir "pieza.mgs"` | Las capas de otro archivo como un grupo (si el archivo tiene `lienzo`, se ignora: así un **elemento** se abre y edita solo, en grande, y la escena lo incluye achicado); admite `x`, `y`, `escala`, `rotacion`, `opacidad`, claves… |
| `grupo "id"` | Agrupa capas; su transformación afecta a los hijos |

### Propiedades comunes

`x`, `y`, `ancho`, `alto`, `escala`, `rotacion` (grados), `opacidad` (0–1), `voltear` (grados alrededor del eje vertical, como una tarjeta que se da vuelta; se anima: `animar voltear desde=0 hasta=85`), `visible`, `bloqueada` (el estudio no deja moverla), `mezcla` (`normal`, `multiplicar`, `pantalla`, `superponer`, `oscurecer`, `aclarar`), `sesgo-x` (se inclina hacia un lado: `-0.2` queda como una cursiva, `1` son 45 grados). Además, todas animables con `clave`/`animar`:
`escala-x` / `escala-y` (aplastar y estirar, encima de `escala`) y `recorte-inicio` / `recorte-fin` / `recorte-desfase`
(«recortar trazado»: qué tramo del contorno se ve, de 0 a 1, y cuánto se corre, en vueltas; en un grupo vale para sus formas).

### Hijos de efecto

| Nodo | Uso |
|---|---|
| `ajuste` | `brillo`, `contraste`, `saturacion`, `sombras`, `calidez` |
| `semitono tamaño=8 angulo=45` | Trama de puntos de imprenta (va antes del filtro: con `duotono`, los puntos salen en las dos tintas) |
| `puntos paso=12 tamaño=1 color= luz=#true relieve=0.2 corre=0 malla=#true giro=0 giro-final= inicio= fin= curva=` | La capa hecha de puntos que caen sobre su forma, como los del teléfono que reconoce una cara. Lo oscuro da puntos grandes; con `luz=#true`, lo claro. Sin `color`, cada punto lleva el de la foto. `giro` la da vuelta como un molde (`giro-final=360 fin="8s"` la hace girar), `relieve` es cuánto sobresale (0–1), `corre` corre los puntos según el relieve y `malla=#true` pone líneas dobladas en vez de puntos. Va bien con una foto sin fondo |
| `resplandor radio= intensidad=` | Halo de luz detrás de la capa (una copia desenfocada); el color de la capa no se lava |
| `trazar inicio= fin= curva=` | El contorno se dibuja de a poco (como a mano). En un `grupo` vale para todas sus formas, también las de un `incluir` (íconos y garabatos de `biblioteca/svg`) |
| `cuadritos tamaño=8 inicio= fin= lejos=400 junta=0 desde-x=0.5 desde-y=0.5 gastado=0 viento= curva= semilla= desarmar=#true` | La capa se arma con pedacitos de sí misma que llegan volando, como un mosaico. Sirve en fotos, textos, formas y grupos. `lejos`: hasta dónde se riegan; `junta`: separación entre ellos ya puestos; `desde-x`/`desde-y` (0–1): por dónde empieza; `gastado` (0–1): cuántos faltan en la orilla; `viento`: hacia dónde se los lleva, en grados (0 derecha, -90 arriba), como polvo; `desarmar=#true`: al revés. Sin `fin=`, la capa queda hecha de cuadritos y quieta. Ejemplo: `ejemplos/portada/abeja.mgs` |
| `revelar "tipo" inicio= fin= suave=0 tamaño= desde-x= desde-y= curva= desarmar=#true` | La capa aparece por zonas. Tipos: `derecha`, `izquierda`, `abajo`, `arriba` (hacia donde avanza la línea), `circulo`, `reloj`, `persianas` (`tamaño` = ancho de cada una) y `mancha` (como tinta que se extiende; `tamaño` = de las manchas). `suave` (0–1) difumina el borde; `desde-x`/`desde-y` ponen el centro; `desarmar=#true` la esconde |
| `onda altura=12 largo=300 velocidad=0.6 sombra=0.2 fija=#true` | La capa ondea como una tela, con luz y sombra en los pliegues. `fija=#true` deja quieto el lado izquierdo, como una bandera en su asta |
| `iluminar mapa= x=0.5 y=0.3 luz=1 ambiente=0.45 brillo=1 color= relieve=1 alcance=1 encendido= corriente=` | Solo en `imagen`: una luz pasa por encima de la foto y sigue su volumen. Se mueve con `clave "2s" x= y= luz= encendido= curva=`. Sin `mapa=`, el volumen sale de lo claro y lo oscuro de la foto. Ver «La luz sobre una foto» en `guias/EFECTOS.md` |
| `escena3d ancho= alto= giro-x= giro-y= giro-z= distancia= campo=` | **Base del 3D**: objetos simples con luz y perspectiva, dibujados en un rectángulo de `ancho`×`alto` (se mueve, escala y anima como cualquier capa). Hijos: `luz dir="x y z" ambiente=0.35`; `caja`/`esfera`/`cilindro`/`plano`/`torno` con `pos="x y z" tam="x y z" giro="x y z" color=`; `girar y desde=0 hasta=360 inicio= fin= curva=` (la escena gira como tornamesa). Unidades: 1 = un cubo de lado 1. Con cámara que camina, faroles, ventanas y niebla: «3D con cámara», más abajo |
| `transparentar "claro"` o `"oscuro"` `desde= hasta= color=` | Deja ver lo de atrás donde la capa es clara (el papel de un grabado, de un escaneo) u oscura (una foto de estudio con fondo negro). A la orilla se le saca el fondo que traía mezclado. `desde`/`hasta` (0–1): qué tan lejos del blanco o del negro empieza a verse y cuándo se ve entera. `color=`: todo lo que queda va de esa tinta. Después de `semitono` deja solo los puntos. Lo oscuro de adentro (unos ojos negros) también se va: si hace falta, pon debajo la misma foto con `quitar-fondo` |
| `camara { clave "0s" mira="x,y" aumento=8 … }` | En un `grupo`: la cámara que se acerca y se aleja. Explicada en «Cámara», más abajo |
| `filtro "nombre"` | `bn`, `sepia`, `invertir`, `un-color` (con `color="#…"`: ese color se queda y lo demás pasa a gris; `parecido=` 0–1, cuánto se le puede parecer, 0.15 si no se dice), `duotono` (con `sombra="#…"` y `luz="#…"`: dos tintas, como un cartel serigrafiado) |
| `desenfoque radio=` | Desenfoque gaussiano |
| `pintura deformar= escala= variacion= cerdas= angulo= borde= semilla=` | Aspecto de acuarela/gouache sobre la capa: borde deformado por ruido, pigmento que varía por zonas, rayado de cerdas (`cerdas`, en dirección `angulo`) y pintura acumulada en el borde (`borde`). La textura depende de la posición: no «hierve» entre frames |
| `grano cantidad=` | Textura de impresión (0–1); fija, no cambia entre frames |
| `quitar-fondo tolerancia=0.12` | Deja solo a la persona o el objeto de una `imagen`. `tolerancia` (0–1): cuánto se le puede parecer el fondo a la figura |
| `recorte x= y= ancho= alto=` | Recorte de la capa |

### Una foto en puntos con volumen

`puntos` convierte una foto en una nube de puntos con relieve, y la hace girar. Esta es una abeja que da una vuelta entera y empieza de nuevo sin que se note:

```kdl
lienzo 1080 1080 duracion="6s" fondo="#0c0a06"
imagen src="abeja-lado.png" x=60 y=250 ancho=960 {
    puntos paso=9 luz=#true color="#ffb52e" giro-final=360 fin="6s" curva="lineal"
}
```

**Cómo sale el relieve.** Se mide qué tan lejos está cada punto de la orilla de la figura: lo del centro queda más cerca y lo del borde, más
atrás. La claridad de la foto le suma un poco. Es un relieve calculado de una sola foto, sin otra imagen que diga la
profundidad: de frente y en ángulo se ve el volumen; de lado se ve como una máscara.

**El tamaño de cada punto** es lo oscuro de la foto (tinta sobre papel) o lo claro con `luz=#true` (luz sobre negro).

| Propiedad | De fábrica | Qué hace |
|---|---|---|
| `paso` | 12 | Píxeles entre un punto y otro (2 a 400). Menos, más detalle y más trabajo |
| `tamaño` | 1 | Agranda o achica todos los puntos. En la malla, el grueso de la línea |
| `color` | el de la foto | Un solo color para todos |
| `luz` | `#false` | `#true`: lo claro da los puntos grandes |
| `relieve` | 0.2 | Cuánto sobresale, de 0 (plano) a 1 |
| `corre` | 0 | De −1 a 1: corre cada punto de lado según el relieve, como la luz de un proyector que entra torcida |
| `malla` | `#false` | `#true`: líneas dobladas sobre la figura en vez de puntos |
| `giro` | 0 | Grados que está volteada |
| `giro-final`, `inicio`, `fin`, `curva` | — | Gira de `giro` a `giro-final` en ese tiempo. Para que la vuelta cierre pareja: 360 y `curva="lineal"` |

Necesita una figura sin fondo: un PNG transparente, o `quitar-fondo` en la misma `imagen`. Sirve también en textos, formas y grupos.

### Texto

Hijos de `texto`: `fuente "familia" peso= tamaño= cursiva= interlineado= espaciado= estirar=` (`espaciado` entre letras en em: `0.1` abre, `-0.02` aprieta; `estirar` ensancha o angosta la letra: 1 es normal), `color`, `alinear` (`izquierda`, `centro`, `derecha`), `sombra x= y= desenfoque= color=`. Admite `\n` para saltos de línea y `ancho=` en la capa para partir líneas.

### Degradados

`forma` acepta `degradado="#color1 #color2 …"` en lugar de `color`, con `angulo=` en grados (0 = de izquierda a derecha, 90 = de arriba abajo, por defecto).

```kdl
forma tipo="rect" ancho=220 alto=84 radio=42 degradado="#f6bd60 #e76f51" angulo=0
```

## 3. Animación

Un lienzo con `duracion=` es una animación. `fps=` es opcional (30 por defecto).
`desenfoque-movimiento=180` enciende el desenfoque de movimiento al exportar (como el interruptor de After Effects):
el número es el ángulo del obturador en grados (180 = medio cuadro, lo normal en cine). Cada cuadro se dibuja 16 veces
dentro de ese tiempo y se promedia; los cuadros donde nada se mueve se dibujan una sola vez.

```kdl
lienzo 1080 1080 duracion="5s" fps=30

// Claves dentro de una capa: tiempos absolutos
forma "sol" tipo="circulo" x=560 y=230 ancho=420 alto=420 color="#f6bd60" {
    clave 0      escala=0
    clave "0.7s" escala=1 curva="rebote"
}

// Pista: las capas solo existen en ese tramo; sus claves son relativas al
// inicio de la pista y animan a todas sus capas
pista desde="3.6s" {
    texto "web" "brasa.cafe" x=1000 y=1000 { alinear "derecha" }
    clave 0      opacidad=0
    clave "0.5s" opacidad=1
}
```

Para «ir de un valor a otro entre dos momentos», `animar` lo dice en una línea (por dentro son
dos claves; antes de `inicio` vale `desde`, después de `fin` vale `hasta`):

```kdl
forma ancho=40 alto=40 color="#d02a20" {
    animar x desde=0 hasta=360 inicio="1s" fin="2s" curva="salida"
    animar opacidad desde=0 hasta=1 fin="0.5s"      // sin inicio= empieza en 0
}
```

Curvas: `lineal`, `suave`, `entrada`, `salida`, `rebote`, `salto` y `resorte` (se pasa, vuelve y se asienta, como un resorte de verdad).
También una bézier exacta, como en After Effects o CSS: `curva="0.33 0 0.67 1"` (x1 y1 x2 y2; si y pasa de 1, se pasa del valor y vuelve).

Si dos `clave` quedan fuera de orden (una con un tiempo menor que la de arriba), sale un aviso:
se ordenan por tiempo y el movimiento quedaría al revés.

| Nodo | Uso |
|---|---|
| `clave t prop=…` | Valor de `x`, `y`, `escala`, `escala-x`, `escala-y`, `rotacion`, `opacidad`, `voltear`, `ancho`, `alto`, `recorte-inicio`, `recorte-fin` o `recorte-desfase` en el instante `t`. Antes de la primera clave y después de la última se mantiene el valor |
| `curva=` | Cómo se llega a esa clave: `lineal` (por defecto), `suave`, `entrada`, `salida`, `rebote`, `salto`, `resorte` o una bézier |
| `pista desde= hasta=` | Las capas de dentro solo existen en ese tramo (`hasta` por defecto = final) |

**Movimiento sin claves.** Lo de siempre se pide por su nombre:

```kdl
lienzo 1080 1080 duracion="6s"
pista desde="0s" hasta="4s" {
    texto "Hola" x=100 y=100 { entra "sube" dura="0.5s"; sale "aparece" }
    grupo {
        cascada "derecha" cada="0.1s"            // sus elementos entran uno tras otro
        texto "Uno" x=100 y=300
        texto "Dos" x=100 y=400
    }
    texto "Palabra por palabra" x=100 y=600 { escalonar por="palabra" cada="0.1s" }
    forma ancho=0 alto=40 x=100 y=800 color="#f9b310" { animar ancho desde=0 hasta=700 fin="1s" curva="salida" }
    forma tipo="circulo" x=-10 y=-10 ancho=20 alto=20 color="#e02424" { seguir d="M 100 900 C 400 700 700 1000 980 850" fin="3s" }
}
```

| Nodo | Uso |
|---|---|
| `entra "tipo"` · `sale "tipo"` | `aparece`, `sube`, `baja`, `izquierda`, `derecha` (hacia donde se mueve), `crece`, `encoge`, `gira`, `voltea`. Con `dura=`, `en=` (cuándo), `distancia=` y `curva=`. Sin `en=`, entra al empezar su pista y sale justo al final. En un `grupo` que crece o gira, pon `pivote=` |
| `cascada "tipo" cada=` (hijo de `grupo`) | Lo mismo, elemento por elemento; `al-reves=#true` empieza por el último |
| `seguir d="M…" fin=` | Recorre un camino SVG a velocidad pareja; `orientar=#true` lo gira hacia donde va. `x` e `y` de la capa quedan como desplazamiento (para centrarla) |
| `clave … ancho= alto=` y `animar ancho` | El tamaño de rectángulos, elipses e imágenes: barras que crecen |
| `subtitulos "voz.srt" x= y= ancho= palabras=3 { fuente…; color… }` | Subtítulos de un `.srt`, `.vtt` o `.palabras` (de `transcribir.py`, con el tiempo de cada palabra). Con `palabras=`, de tantas en tantas. También `desde=`, `mayusculas=#true` y `sin-entrada=#true` |

Los cuadros en que nada se mueve no se vuelven a dibujar: una pausa para leer casi no cuesta.

Bucles: `ciclo="0.5s"` en una capa repite sus claves cada medio segundo; `desfase="0.1s"` lo adelanta (útil para escalonar varias capas iguales).

Tiempos: `"1.5s"`, `"300ms"` o un número de frame (`45`). Las claves de un `grupo` animan el grupo entero; las de una capa dentro de un grupo son relativas al grupo en posición, no en tiempo.

### Cámara

`camara` va dentro de un `grupo` y mueve todo lo que hay en él. `mira` es el punto del dibujo que queda en el centro del
lienzo y `aumento`, de qué tamaño se ve (1 = como está dibujado). Lo que queda fuera del grupo no se mueve: ahí van los títulos.

```kdl
lienzo 1280 720 duracion="6s"
grupo {
    camara {
        clave "0s" mira="849,513" aumento=8
        clave "4s" mira="640,480" aumento=0.75
        clave "6s" aumento=0.8 curva="lineal"
    }
    imagen src="abeja.jpg" ancho=1280
}
```

Arranca y frena sola; con `curva=` se cambia, igual que en las demás claves. Lo que una clave no dice sigue como en la
anterior. `giro=` la inclina, en grados. El aumento y el recorrido van parejos: la toma va derecho a donde mira.
Con `escala`, `x` y `y` cada uno sigue su propia curva y la imagen se va de lado en los acercamientos grandes.
En una pieza quieta, `camara mira="x,y" aumento=2` sirve para encuadrar.

### Audio

```kdl
audio "assets/musica.wav" volumen=0.8 entrada="0.5s" salida="1s"
audio "assets/golpe.wav" desde="2s"
```

Se mezclan todas las pistas. `desde` = segundo en que empieza, `entrada`/`salida` = fundidos (la salida termina con el video). WAV, MP3, OGG… (lo que lea ffmpeg). El GIF no lleva sonido.

### Percusión (escritor de beats)

```kdl
percusion bpm=104 compases=8 swing=0.12 volumen=0.8 {
    bombo   "X... ..x. x... ...."
    caja    ".... x... .... x..."
    hihat   "x.x. x.x. x.x. x.xx" volumen=0.6
    bajo    "x..x ..x. x... x.x." notas="A1 A1 C2 E2" entra=3
    marimba "x.x. ..x. .x.. x..." notas="A4 C5 E5 G5" sale=6
    muestra "assets/tambor.wav" "x... .... x.x. ...."
    toque "ding" en="2.1s 5.4s"
}
```

Cada línea es un instrumento con su patrón de pasos: `x` golpe, `X` acento, `.` silencio (espacios y `|`
solo ordenan). Por defecto hay 16 pasos por compás (`pasos=`); el patrón se repite. `entra=`/`sale=` son
compases (desde 1). `notas=` rota por los golpes (bajo, marimba, tom). Instrumentos: bombo, caja, hihat,
abierto, palmas, tom, cencerro, maraca, bajo, marimba, pop, whoosh, clic, ding; `muestra` dispara un WAV
de 16 bits. `toque` pone un sonido suelto en segundos exactos (efectos). Se sintetiza al leer la pieza
(con caché en `.cache/percusion/`), pico a −1 dB, y deja al lado su `.ritmo` exacto: `magnoaidesign linea-tiempo`
revisa el pulso sin analizar nada. Admite `desde=`, `salida=` y `atenuar=` como `audio`.

### Voz

```kdl
audio "assets/musica.wav" volumen=0.55 atenuar=0.35
voz "¿Todavía anotás el fiado en un cuaderno?" desde="0.4s" velocidad=1.05
```

`voz` genera la locución con Piper al exportar (`voz=` elige el modelo; por defecto `es_MX-ald-medium`). `atenuar=` en un `audio` baja su volumen a ese factor mientras habla una voz. Las voces son las de [Piper](https://github.com/rhasspy/piper).

Exportar: `magnoaidesign render anim.mgs -o anim.mp4` (también `.webm` y `.gif`), un instante con `-t 1.5s` o `-f 45`, o un PNG por frame con `-o frames/f_%04d.png`.

## 4. Texto, máscaras y video

### Lo que se le puede hacer a un texto y a un grupo

| Herramienta | Uso |
|---|---|
| `trazo color= grosor=` (hijo de `texto`) | Trazo centrado sobre el borde de cada letra, encima del relleno (como `-webkit-text-stroke` de CSS) |
| `contorno color= grosor=` (hijo de `texto`) | Borde alrededor de las letras; con `sombra … desenfoque=0` da el titular de cartel |
| `curva radio=` (hijo de `texto`) | Texto sobre un círculo (sellos, logos). Positivo: arriba, en el sentido del reloj; negativo: abajo, con las letras derechas. Con curva, `x` e `y` son el centro del círculo: arriba y abajo comparten centro |
| `contar desde= hasta= inicio= fin= decimales= ceros= curva=` (hijo de `texto`) | El número cuenta con el tiempo; va donde el texto dice `{n}` (p. ej. `"{n}%"`, `"frame {n} / 0840"` con `ceros=4`) |
| `escalonar inicio= cada= dura= sube= curva=` (hijo de `texto`) | Letra por letra (o `por="palabra"`, `por="linea"`): cada letra entra `cada` segundos después de la anterior, sube `sube` px (negativo = cae) y aparece en `dura` s. Curva por defecto «rebote» |
| `mascara { formas }` (hijo de `grupo`/`incluir`) | Recorta el grupo a esas formas: fotos en círculo, en mancha, en papel rasgado |
| `forma tipo="estrella" puntas= interior=` | Estrellas y estallidos de precio |
| `pivote="x,y"` (en `grupo`/`incluir`) | Punto sobre el que el grupo gira y escala (para que rebote desde su centro) |
| `audio "mi-voz.wav" voz=#true` | Tu grabación; baja la música que tenga `atenuar=` mientras suena |

### Video de entrada (grabaciones de pantalla, clips)

```kdl
lienzo 1080 1920 duracion="15.5s"

grupo "pantalla" x=117 y=660 {
    mascara { forma ancho=845 alto=528 }        // solo se ve dentro de la pantalla
    grupo "zoom" pivote="422,264" {
        clave "1.3s" escala=1
        clave "1.7s" escala=1.7 x=240 y=97 curva="suave"   // zoom al botón
        video "assets/grabacion.mp4" ancho=845 desde="1s" inicio="0.5s" {
            tramo desde="8.3s" hasta="8.8s" velocidad=3     // tiempo muerto, ×3
        }
        incluir "biblioteca/componentes/clic.mgs" x=29 y=62 escala=0.7 pivote="60,60" t0=1.5 t1=1.65 t2=2.1
    }
}
```

| Propiedad | Uso |
|---|---|
| `ancho` / `alto` | Tamaño en el lienzo (con uno solo se mantiene la proporción) |
| `desde` | Segundo de la animación en que empieza a reproducirse |
| `inicio` | Segundo de la grabación que se ve al empezar (para cortar el principio) |
| `dura` | Cuántos segundos de la grabación se usan. Con esto solo se extrae ese pedazo: sirve para sacar tomas de un video largo |
| `velocidad` | Velocidad normal (1 = tiempo real) |
| `vaiven=#true` | El pedazo de `dura` va hasta el final, se devuelve y vuelve a empezar, sin corte. Para fondos y portadas que se repiten: si la pieza dura un número entero de idas y vueltas (`dura` × 2), el final empalma con el principio. Sirve en gestos que se ven igual al revés (teclear, peinar), no en gente caminando ni agua cayendo |
| `tramo desde= hasta= velocidad=` | Tramos acelerados o lentos, en segundos desde que empieza el video |

Un `ajuste`, un `filtro` o cualquier otro efecto va adentro de las llaves del `video`. Para que dure solo un tramo, el clip se pone
dos veces, cada una en su `pista`, y la segunda con el `inicio=` que le toca. El video final mide lo que diga `duracion=`; `inicio=` corta el principio del clip. El sonido del clip
no viene con él: se pone el mismo archivo en `audio`, con el mismo `desde=`, `inicio=` y `dura=`:

```
video "assets/entrevista.mp4" ancho=1280 desde="2s" inicio="258s" dura="6s"
audio "assets/entrevista.mp4" desde="2s" inicio="258s" dura="6s" entrada="0.1s" salida="0.3s"
```

Si la entrevista trae música pegada, `solo-voz=#true` en el `audio` deja la voz y quita la música. Así se juntan pedazos de varios videos y se pone
una sola música por debajo, sin que salte en cada corte. La grabación tiene que estar en estéreo, con la voz al centro. Conviene empezar el pedazo
un poco antes de la palabra: si `inicio=` cae encima, la palabra sale cortada.

Los frames se extraen una vez con ffmpeg a 30 fps y se guardan en `.cache/video/`. Es una capa más: se le aplican claves, máscaras, efectos y grupos. Componentes útiles: `marco-portatil`, `clic`, `llamada`.

## 5. Reutilizar

`incluir "pieza.mgs" x=… y=… escala=…` ya funciona: por ejemplo, un dibujo guardado en `marca/hoja.mgs` se usa en todas las piezas. Los errores del fragmento se marcan en la línea del `incluir` como `pieza.mgs:línea:col: mensaje`.

**Varias piezas en un archivo.** Un proyecto es un solo `.mgs`: cada `pieza "nombre" { lienzo …; … }` (al borde izquierdo, sin sangría) es un diseño, y lo que
está fuera es de todas. Los comandos hacen todas, o una con `--pieza nombre`. Ver [guias/REGLAS.md](guias/REGLAS.md).

**Plantillas con datos.** Una pieza puede declarar sus campos con valores de prueba y usarlos con `{{campo}}`:

```kdl
lienzo 816 1056
parametros nombre="NOMBRE DE PRUEBA" taller="Barbería"
texto "{{nombre}}" x=408 y=320 ancho=760 ajustar=#true { alinear "centro" }
```

En el estudio se ve con los de prueba; al exportar se llenan con `--dato`:
`magnoaidesign render diploma.mgs --dato nombre="Ana Martínez" --dato taller="Cocina" -o ana.png`.
Si se pide negrita (`peso=700`) y la fuente no la trae, se engorda como lo hace el navegador (negrita sintética).

**Documentos con datos JSON** (facturas, tickets, reportes; tablas, páginas, QR, códigos de barras): [guias/DOCUMENTOS.md](guias/DOCUMENTOS.md).
**Pedirlos desde otro sistema** (`magnoaidesign servir`): [guias/INTEGRAR.md](guias/INTEGRAR.md).

**PDF vectorial** (para diplomas, certificados, cualquier documento): `magnoaidesign pdf plantilla.mgs -o salida.pdf`.
El texto va como **texto real** (se selecciona y se busca) con su fuente incrustada (solo las letras usadas), las formas
como trazados y cada imagen **una sola vez** aunque salga en todas las páginas. La hoja mide lo que mida el `lienzo`
(a 96 px por pulgada: carta = `lienzo 816 1056`, oficio = `816 1248`, legal = `816 1344`, A4 = `794 1123`). Con una lista de registros,
una página por registro:

```bash
magnoaidesign pdf diploma.mgs --datos alumnos.json --dato taller="Cocina" -o diplomas.pdf
# alumnos.json: [{"nombre": "Ana Martínez", "DNI": "0000-0000-00000"}, {"nombre": "Luis Pineda", "DNI": "…"}]
```

**Los efectos también van.** Las sombras, los desenfoques, el semitono, la pintura, el 3D, el texto en curva y las máscaras con fotos se dibujan a
300 puntos por pulgada y entran en su lugar como imagen; en carteles de más de 14 pulgadas, con un poco menos. Las letras que llevan sombra o contorno siguen siendo letras, y el texto que quedó
dentro de un efecto se puede buscar y copiar igual. Lo que se repite en todas las hojas se guarda una sola vez. Para piezas con movimiento o video, exporta con `render` a MP4, WebM o GIF.

**SVG editable** (para retocar en Figma, Inkscape, Illustrator o Affinity): `magnoaidesign svg plantilla.mgs -o salida.svg`.
Cada capa sale con su nombre como `id` (así aparece en el panel de capas), las formas como trazados, el texto como
**texto real** (una línea por `<text>`, con su fuente, tamaño, peso, color y espaciado) y las imágenes incrustadas.
Las fuentes tienen que estar instaladas en el programa que lo abre; con `--incrustar-fuentes` van dentro del archivo
para que un navegador lo muestre igual (pesa más). Con `--datos`, un archivo por registro (`nombre-001.svg`…).
En Canva, el SVG funciona ideal para logos y fondos.
La sombra, el contorno, el desenfoque, el resplandor y la `mezcla` salen como efectos editables en el editor vectorial; los efectos de píxel, el 3D y el texto en curva se incrustan al doble de resolución para conservar el aspecto exacto.

**Repetir con números y cuentas.** `repetir 60 { … }` hace 60 copias. Adentro, `{{= … }}` es una cuenta: `i` es el
número de la copia (de 0 a 59) y `n`, cuántas son. Sirve en cualquier parte: capas, claves, efectos y objetos del 3D.

```kdl
lienzo 1080 1080 fondo="#0b1d2a"
// los minutos de un reloj: cada cinco, una raya más gruesa
repetir 60 {
    grupo x=540 y=540 rotacion="{{= i * 6 }}" {
        forma tipo="rect" x="{{= si(i % 5 == 0, -5, -2) }}" y=-460 ancho="{{= si(i % 5 == 0, 10, 4) }}" alto=50 color="#e9d8a6"
    }
}
```

Una calle con edificios de altura distinta, uno dentro de otro (`como=` le pone nombre al número):

```kdl
escena3d ancho=1080 alto=1080 campo=55 {
    camara pos="0 2.5 -14" mira="0 5 40"
    plano pos="0 0 50" tam="60 1 160" color="#33404d"
    repetir 2 como="lado" {
        repetir 12 {
            caja pos="{{= lado * 16 - 8 }} {{= 3 + azar(i + lado * 50) * 4 }} {{= i * 9 }}" tam="7 {{= 6 + azar(i + lado * 50) * 8 }} 7" ventanas="4 8"
        }
    }
}
```

Hay `+ - * / % ^`, `( )`, `< <= > >= == !=`, `pi` y las funciones `sen`, `cos`, `tan` (en grados), `angulo(x, y)`, `raiz`, `exp`, `abs`,
`piso`, `techo`, `redondear`, `min`, `max`, `mezcla(a, b, cuánto)`, `si(pregunta, sí, no)` y `azar(número)`, que da entre 0 y 1
y siempre lo mismo para el mismo número. La cuenta va entre comillas: `x="{{= i * 30 }}"`. También puede usar los campos de
`parametros` y, en un `repetir` de una lista, los de cada elemento: `{{= precio * cantidad | moneda }}`. Lo que va tras `|` da la forma
(`moneda`, `miles`, `fecha`…): la lista está en [Documentos con datos](guias/DOCUMENTOS.md). Fuera de `repetir` sirve
para sacar una medida: `x="{{= 1080 / 3 }}"`. Entre todas, hasta 20,000 copias.

**Componentes con parámetros.** Un fragmento declara sus valores por defecto con `parametros` y los usa con `{{nombre}}`:

```kdl
// pildora.mgs
parametros texto="Botón" fondo="#0b1440" ancho=420 centro=210
forma tipo="rect" ancho={{ancho}} alto=96 radio=999 color="{{fondo}}"
texto "{{texto}}" x={{centro}} y=24 { alinear "centro" }
```

```kdl
incluir "biblioteca/componentes/pildora.mgs" x=60 y=1500 texto="Todo incluido" ancho=500 centro=250
```

Los parámetros también entran en las cuentas del componente (`clave "{{= sale + 0.5 }}s"`), y al incluirlo se le puede pasar otra cuenta: `sale="{{= t2 + 1 }}"`.

Las propiedades del `incluir` que no son de capa (`x`, `y`, `escala`…) son parámetros. Un parámetro mal escrito da un aviso; uno que falta, un error. Los `src=` que pasas se buscan en tu carpeta. Componentes listos en `biblioteca/componentes/`.

**Dibujos y animaciones de afuera.** `incluir` también lee un `.svg` o una animación Lottie (`.json`, la que se exporta de After Effects), sin convertirlos antes:

```kdl
incluir "icono.svg" x=100 y=100 escala=5 color="#0a5fc0"
incluir "campana.json" x=300 y=80
```

Lo que el SVG pinta con `currentColor` queda como parámetro `color`; y si son trazos, también `grosor`. Para cambiarlos por dentro,
`magnoaidesign traer icono.svg campana.json` deja un `.mgs` al lado de cada uno. Lo que no se puede traer (textos, fotos de adentro, filtros) sale en un aviso.

## 6. Errores

El parser devuelve errores con **línea y columna** y un mensaje en español:

```
proyecto.mgs:14:5  propiedad desconocida «tamano» en «fuente»; ¿quisiste decir «tamaño»?
```

Si el archivo tiene un error, `magnoaidesign vigilar` sigue mostrando el último diseño válido y marca el error.

## 7. Los comandos

| Comando | Qué hace |
|---|---|
| `render pieza.mgs -o salida.png` | La imagen (`.png`, `.jpg`, `.webp`) o la animación (`.mp4`, `.webm`, `.gif`). `-t 1.5s` o `-f 45`: un instante. `--escala 2`: al doble. `--ligero`: video comprimido para una página. `--solo id` y `--zoom`: un elemento. `--pagina 2`: una hoja. `--cuadricula`: con guías. `--perfil`: cuánto tardó cada parte |
| `pdf` · `svg` | Documento con texto real · dibujo editable. Los dos explicados arriba |
| `validar` | Revisa el archivo sin dibujarlo |
| `linea-tiempo` | Cuenta con texto qué pasa y cuándo, qué se tapa y qué se sale |
| `alinear` | Qué está alineado con qué, y lo que está casi alineado |
| `vigilar` | Lo muestra en una página que se actualiza al guardar |
| `servir carpeta` | Otro sistema le pide documentos con sus datos |
| `traer dibujo.svg anim.json` | Los deja como `.mgs` para cambiarlos |
| `calcar logo.png` | Una imagen convertida en trazos. `--colores`, `--manchas`, `--diferencia`, `--ampliar`, `--suavizar`, `--recorte x,y,ancho,alto` y `--fragmento` |
| `regiones foto.png` | Quita un fondo por color: `--punto x,y`, `--region`, `--tolerancia`, `--analizar` |
| `partitura musica.abc` | Una partitura ABC, a WAV |
| `azar 24` · `azar listas.txt` | Un número al azar · el sorteo de las listas que escribiste |
| `info` | Qué versión es y por dónde empezar |

En todos, `--pieza nombre` escoge una de un archivo con varias; `--dato campo=valor` y `--datos lista.json` llenan los campos en `render`, `pdf` y `svg`.
Cada uno explica lo suyo con `--help`.

## 8. Editar por elementos

- Cada elemento importante vive en su propio archivo con su `lienzo` (p. ej. `elementos/pelicano.mgs`, dibujado en 400×400 para trabajarlo con detalle). La escena lo pone con `grupo "pelicano" x= y= { incluir "elementos/pelicano.mgs" escala=0.46 }`.
- `magnoaidesign render escena.mgs --solo <id>` dibuja **solo ese elemento**, recortado a su tamaño y ampliado (lo vuelve a dibujar en grande, no lo estira). Sale como `escena-<id>.png`; `--zoom 4` fija el aumento. Si el id no existe, lista ids que sí existen.

### Revisar sin ver: `linea-tiempo`

`magnoaidesign linea-tiempo pieza.mgs` contesta con texto qué se superpone, qué queda tapado y qué se sale del
lienzo. En una animación dice además en qué segundo pasa, y qué texto no da tiempo a leer. Sirve igual en una pieza
fija (un cartel, una tarjeta) y le dice a la IA dónde está cada cosa, además de lo que ve en la imagen.

### 3D con cámara, faroles y ventanas

Para contar algo dentro de una escena, no solo girar un objeto. Ejemplo completo: `ejemplos/videos/ultimo/`.

```kdl
escena3d ancho=1080 alto=1920 campo=50 mojado=0.55 resplandor=0.9 {
    luz dir="0.3 1 -0.5" ambiente=0.12
    niebla color="#2c1701" desde=14 hasta=75
    camara curva="lineal" { clave "0s" pos="0.9 1 -3" mira="0 1.4 6"; clave "6s" pos="-0.7 1.5 16" mira="0 1.4 26" }
    foco pos="4 3.8 12" color="#ffb765" alcance=9 fuerza=1.6
    plano pos="0 0 50" tam="140 1 240" color="#5a4634"
    caja pos="-10 5 20" tam="8 10 8" color="#a08468" ventanas="5 7" encendidas=0 { clave "1s" encendidas=0; clave "3s" encendidas=0.8 }
    conjunto "ella" pos="0 0 1" {
        clave "0s" pos="0 0 1"; clave "6s" pos="0 0 19"
        cilindro pos="0.1 0.64 0" tam="0.15 0.46 0.16" pivote="0 0.22 0" vaiven="x 34 0.74 0" color="#c08a62"
    }
}
```

| Parte | Qué hace |
|---|---|
| `camara pos= mira=` | Desde dónde y hacia dónde se mira. Con `clave "2s" pos= mira=` camina. Frena en las puntas; con `curva="lineal"` va al mismo paso (para seguir a alguien). Con cámara no cuentan `giro-*` ni `distancia` |
| `foco pos= color= alcance= fuerza=` | Farol: alumbra lo que tiene cerca. Claves con `pos` y `fuerza` |
| `niebla color= desde= hasta=` | Lo lejano se pierde en ese color. Usá el mismo del `lienzo` |
| `mojado=` (0–1) | Los `plano` reflejan la escena, como una calle recién llovida |
| `resplandor=` | Halo alrededor de lo que brilla |
| `brillo=` en un objeto | Luz propia. Se anima con claves |
| `ventanas="columnas filas"` · `luz-ventana=` · `encendidas=` (0–1) | Ventanas en los cuatro costados de una `caja` y qué parte está encendida |
| `torno perfil="radio,altura radio,altura …"` | Una pieza de torno: el perfil, de arriba abajo, da la vuelta (jarrón, botella, trompo). Con pocos puntos basta: se une con una curva. Sin `tam=`, mide lo que dicen los puntos. `pos` es su centro, como en las demás formas |
| `textura="imagen.png"` | La imagen va pegada al objeto y lo sigue cuando gira. Da la vuelta entera a `torno`, `cilindro` y `esfera`; va una vez en cada cara de la `caja`. Puede ser otra pieza `.mgs` ya sacada en PNG |
| `barniz=` (0–1) | El brillo de lo vidriado o lo pulido |
| `conjunto "nombre" pos= giro= escala=` | Varias piezas que se mueven juntas. Claves con `pos` y `giro` |
| `pivote="x y z"` · `vaiven="eje grados segundos fase"` | La pieza gira desde ese punto (una pierna, desde la cadera) y va y viene sola |

Los objetos y conjuntos llevan `clave "2s" pos= giro=` propias. Las unidades son libres; con 1 = un metro salen bien las personas. La sombra en el suelo es una `forma tipo="elipse"` oscura con `desenfoque`.

## 9. Todo, en una lista

Entre paréntesis, el valor de fábrica: lo que vale si no se escribe. Los tiempos van como `"2s"` o en cuadros.

### El archivo

| Nodo | Propiedades y lo que lleva adentro |
|---|---|
| `lienzo ancho alto` o `lienzo "carta"` | `fondo` (blanco), `duracion`, `fps` (30), `desenfoque-movimiento` (apagado), `horizontal` (`#false`), `margen` (16, abajo de un ticket). Hojas: `carta`, `oficio`, `legal`, `a3`, `a4`, `a5`, `ticket80`, `ticket58`; o un ancho y `"auto"` |
| `pieza "nombre" { }` | Un diseño dentro de un archivo con varios |
| `parametros campo="valor"` | Los campos y su valor de prueba |
| `datos-prueba "datos.json"` | Llena la plantilla mientras se diseña |
| `incluir "archivo"` | Un `.mgs`, un `.svg` o un Lottie `.json`. Más los parámetros que el archivo pida. Los que se llaman `src` o empiezan con `src-` son archivos de tu carpeta |
| `si "{{campo}}" { }` · `si-no { }` | `es`, `no-es`, `mayor`, `menor` |
| `repetir 12 { }` o `repetir "lista" { }` | `x`, `y`, `x-paso`, `y-paso`, `columnas`, `como` |

### Las capas

Todas llevan `x` (0), `y` (0), `escala` (1), `escala-x` (1), `escala-y` (1), `rotacion` (0), `voltear` (0), `sesgo-x` (0), `opacidad` (1), `visible` (`#true`), `bloqueada` (`#false`), `mezcla` (`normal`),
`recorte-inicio` (0), `recorte-fin` (1), `recorte-desfase` (0), `ciclo`, `desfase` (0), `paginas` (`todas`, `primera`, `resto`, `ultima`, `"2"`, `"2-4"`) y, dentro de un `flujo`, `con-siguiente`.
Y adentro: `clave`, `animar`, `entra`, `sale`, `seguir` y los efectos de más abajo.

| Capa | Propiedades | Hijos propios |
|---|---|---|
| `imagen` | `src`, `ancho`, `alto`, `cuadros`, `fps` (el del lienzo) | `recorte`, `quitar-fondo` |
| `video` | `ancho`, `alto`, `desde` (0), `inicio` (0), `dura`, `velocidad` (1), `vaiven` | `tramo desde= hasta= velocidad=` |
| `texto` | `ancho`, `alto`, `ajustar` (`#false`, `#true`, `"palabras"`), `subrayado`, `tachado` | los de «Texto», aquí abajo |
| `forma` | `tipo` (`rect`) y las de «Formas», aquí abajo | |
| `grupo` | `pivote="x,y"` (su centro) | capas, `mascara { }`, `cascada`, `camara` |
| `incluir` | `pivote="x,y"` | `mascara { }` |
| `qr "texto"` | `tamaño`, `color`, `fondo`, `correccion` (`M`; también `L`, `Q`, `H`), `margen` (4) | |
| `barras "número"` | `tipo` (`code128`, `ean13`, `upca`), `ancho`, `alto`, `color`, `texto` | `fuente` |
| `escena3d` | `ancho` (800), `alto` (800), `giro-x` (−20), `giro-y` (30), `giro-z` (0), `distancia` (4), `campo` (40), `mojado` (0), `resplandor` (0) | los de «3D», aquí abajo |

### Texto

| Hijo | Propiedades |
|---|---|
| `fuente "familia"` | `peso` (400, de 100 a 900), `tamaño` (32), `cursiva` (`#false`), `interlineado` (1.2), `espaciado` (0), `estirar` (1, hasta 3) |
| `color "#…"` · `alinear "…"` | negro · `izquierda`, `centro`, `derecha` |
| `sombra` | `x` (0), `y` (4), `desenfoque` (8), `color` (`#00000080`) |
| `contorno` · `trazo` | `color` (negro), `grosor` (4 y 1; hasta 40) |
| `curva` | `radio`, de 10 en adelante; negativo, por abajo |
| `contar` | `desde` (0), `hasta` (100), `inicio` (0), `fin`, `decimales` (0), `ceros` (0), `curva` |
| `escalonar` | `por` (`letra`, `palabra`, `linea`), `inicio` (0), `cada` (0.05 s), `dura` (0.35 s), `sube` (40), `curva` |

### Formas

`color` (negro), `borde`, `grosor` (2; en líneas, 4), `remate` (`recto`, `redondo`, `cuadrado`, `chaflan`), `degradado="#a #b"` con `angulo` (90).

| `tipo` | Lo suyo |
|---|---|
| `rect` | `ancho`, `alto`, `radio` (0) |
| `circulo`, `elipse` | `ancho`, `alto` |
| `linea` | `x2`, `y2` |
| `poligono`, `trazo` | `puntos="x,y x,y"`; de 3 y de 2 puntos en adelante |
| `ruta` | `d`, `regla` (`nocero`, `parimpar`) |
| `estrella` | `ancho`, `alto`, `puntas` (5, de 3 a 64), `interior` (0.5) |
| `mancha` | `ancho`, `alto`, `irregular` (0.3), `puas` (0), `gotas` (0), `semilla` (1) |
| `pincelada` | `puntos`, `grosor` (40), `pelos` (2.2 × grosor), `carga` (0.85), `variacion` (0.25), `punta` (0), `matiz` (0), `semilla` (1) |
| `pelos` | `puntos`, `color2`, `largo` (30), `grosor` (2), `viento` (−74), `densidad` (largo × grosor × 0.6), `desborde` (0), `suave` (0.35), `base`, `claros`, `claros2`, `matiz` (9), `dispersion` (8), `tono-angulo`, `liso` (`#true`), `punta` (1), `variacion` (0.2), `semilla` (1) |

### Efectos

| Efecto | Propiedades |
|---|---|
| `ajuste` | `brillo` (1), `contraste` (1), `saturacion` (1), `sombras` (1; más, aclara lo oscuro), `calidez` (0; de -1 azulado a 1 amarillento) |
| `filtro "nombre"` | `bn`, `sepia`, `invertir`, `duotono` (`sombra`, `luz`), `un-color` (`color`, `parecido` 0.15) |
| `desenfoque` · `grano` | `radio` (4) · `cantidad` (0.1) |
| `resplandor` | `radio` (18), `intensidad` (1) |
| `semitono` | `tamaño` (8), `angulo` (45) |
| `puntos` | `paso` (12), `tamaño` (1), `color`, `luz` (`#false`), `relieve` (0.2), `corre` (0), `malla` (`#false`), `giro` (0), `giro-final`, `inicio`, `fin`, `curva` |
| `pintura` | `deformar` (6), `escala` (40), `variacion` (0.25), `cerdas` (0), `angulo` (0), `borde` (0.3), `semilla` (1) |
| `transparentar "claro"` / `"oscuro"` | `desde` (0.06), `hasta` (0.9 en claro, 0.35 en oscuro), `color` |
| `cuadritos` | `tamaño` (8), `junta` (0), `lejos` (400), `desde-x` (0.5), `desde-y` (0.5), `gastado` (0), `viento`, `semilla` (1), `inicio`, `fin`, `curva`, `desarmar` (`#false`) |
| `revelar "tipo"` | `derecha`, `izquierda`, `arriba`, `abajo`, `circulo`, `reloj`, `persianas`, `mancha`. `tamaño` (80; mancha, 160), `suave` (0; mancha, 0.06), `desde-x` (0.5), `desde-y` (0.5), `semilla` (1), `inicio`, `fin`, `curva`, `desarmar` (`#false`) |
| `onda` | `altura` (12), `largo` (300), `velocidad` (0.6), `sombra` (0.2), `fija` (`#false`) |
| `iluminar` | `mapa`, `x` (0.5), `y` (0.3), `luz` (1), `ambiente` (0.45), `brillo` (1), `color` (`#fff5e0`), `relieve` (1), `alcance` (1), `encendido` (1), `corriente` (0). Hijas `clave "2s"`: `x`, `y`, `luz`, `encendido`, `curva` |
| `trazar` | `inicio` (0), `fin`, `curva` |
| `recorte` · `quitar-fondo` | `x`, `y`, `ancho`, `alto` · `tolerancia` (0.12). Los dos, solo en `imagen` |

### Movimiento

| Nodo | Propiedades |
|---|---|
| `clave tiempo` | `x`, `y`, `ancho`, `alto`, `escala`, `escala-x`, `escala-y`, `rotacion`, `opacidad`, `voltear`, `recorte-inicio`, `recorte-fin`, `recorte-desfase`, `curva` (`lineal`) |
| `animar propiedad` | `desde`, `hasta`, `inicio` (0), `fin`, `curva` |
| `pista` | `desde` (0), `hasta` (el final) |
| `entra "tipo"` · `sale "tipo"` | `en`, `dura` (0.5 s y 0.35 s), `distancia` (48), `curva` |
| `cascada "tipo"` | `en` (0), `cada` (0.08 s), `dura` (0.5 s), `distancia` (48), `al-reves` (`#false`), `curva` |
| `seguir` | `d`, `inicio` (0), `fin`, `orientar` (`#false`), `curva` |
| `camara` en un `grupo` | `mira`, `aumento`, `giro`, `curva`; o esas mismas en sus `clave` |

Curvas: `lineal`, `suave`, `entrada`, `salida`, `rebote`, `salto`, `resorte` o cuatro números `"x1 y1 x2 y2"`.

### 3D

| Nodo | Propiedades |
|---|---|
| `luz` | `dir`, `ambiente` (0.35) |
| `camara` | `pos`, `mira`, `curva` (`suave` o `lineal`); adentro, `clave tiempo pos= mira=` |
| `niebla` | `color` (negro), `desde` (0), `hasta` (40) |
| `foco` | `pos`, `color` (`#ffdcaa`), `alcance` (6), `fuerza` (1); con `clave` |
| `girar x`, `y` o `z` | `desde`, `hasta` (una vuelta más), `inicio` (0), `fin`, `curva` (`lineal`) |
| `caja`, `esfera`, `cilindro`, `plano`, `torno` | `pos`, `tam`, `giro`, `color`, `brillo`, `barniz`, `textura`, `pivote`, `vaiven`; la caja, `ventanas`, `luz-ventana`, `encendidas`; el torno, `perfil`. Con `clave` de `pos`, `giro`, `brillo` y `encendidas` |
| `conjunto "nombre"` | `pos`, `giro`, `escala` (1); con `clave` de `pos` y `giro` |

### Sonido

| Nodo | Propiedades |
|---|---|
| `audio "archivo"` | `volumen` (1), `desde` (0), `inicio` (0), `dura`, `entrada` (0), `salida` (0), `atenuar`, `voz` (`#false`), `solo-voz` (`#false`) |
| `voz "lo que dice"` | `voz` (`es_MX-ald-medium`), `velocidad` (1), `volumen` (1), `desde` (0) |
| `percusion` | `bpm` (100), `compases` (4), `pasos` (16), `swing` (0), `volumen` (1), `desde` (0), `salida` (0), `atenuar` |
| `bombo`, `caja`, `hihat`, `abierto`, `palmas`, `tom`, `cencerro`, `maraca`, `bajo`, `marimba`, `pop`, `whoosh`, `clic`, `ding`, `muestra "archivo.wav"` | el patrón, `volumen` (1), `entra` (1), `sale`, `notas` (`A1`, `C#2`, `Eb3`) |
| `toque "sonido"` | `en="2.1s 5.4s"` |
| `subtitulos "archivo"` | `x`, `y`, `ancho`, `palabras`, `desde` (0), `mayusculas` (`#false`), `sin-entrada` (`#false`); adentro, los hijos de `texto` |

Todo lo que suena se suma y al final lleva un tope: aunque la voz y la música juntas se pasen de volumen, no raspa.

### Documentos

| Nodo | Propiedades y lo que lleva adentro |
|---|---|
| `flujo` | `x`, `y`, `ancho`, `hasta`, `sigue`, `separacion`. Adentro: capas, `tabla`, `espacio 20`, `salto` |
| `pagina { }` | Una hoja con lo suyo |
| `tabla "lista"` | `x`, `y`, `ancho`, `hasta`, `sigue`, `relleno` (8), `relleno-alto` (6), `rayas`, `linea`, `grosor` (1), `centrado` (`#false`), `sin-encabezado` (`#false`) |
| `encabezado`, `cuerpo` | `color`, `fondo`; adentro, `fuente` |
| `columna "título" "{{.campo}}"` | `ancho`, `alinear`, `negrita`, `color` |
| `fila "a" "b"` · `total "nombre" "valor"` · `vacia "texto"` | en `total`: `fuerte`, `color`, `fondo` |

Formatos tras `|`: `moneda`, `miles`, `decimales`, `porcentaje`, `letras`, `fecha`, `mayusculas`, `minusculas`, `defecto`, `suma`, `cuenta`. En las plantillas,
`{{pagina}}`, `{{paginas}}` e `{{indice}}` se llenan solos.

### Para que salga bien

- La sombra de un objeto 3D se dibuja en el suelo: una `forma tipo="elipse"` oscura con `desenfoque`, debajo de la `escena3d`.
- Un letrero en 3D es una `caja` con el texto de `textura`: sacá el texto en PNG y ponelo ahí.
- Las piezas con movimiento se exportan a MP4, WebM o GIF; PDF y SVG generan la lámina fija lista para imprimir o editar.
- Al traer un SVG, el texto se pasa antes a trazos, y las fotos se ponen con `imagen`.
- El relieve de `puntos` sale de una foto de frente: luce más con giros cortos.
