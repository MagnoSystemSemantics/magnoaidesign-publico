<p align="center">
  <img src="marca/logo-magnoaidesign.png" width="100%" alt="MagnoAiDesign, de Magno Systems Semantics">
</p>

Tu IA ya sabe crear piezas por su cuenta. Aquí te compartimos cómo las hacemos nosotros.

Con el programa y las reglas hacés tus propias piezas. Y si te gusta una de las nuestras, llevate [su archivo](ejemplos) y cambiale lo que quieras, con todo gusto.

<p>
  <a href="guias/ABEJA.md"><img src="imagenes/portada.webp" width="100%" alt="MagnoAiDesign. El nombre se mezcla con los renglones de un archivo .mgs, los renglones forman una abeja y la abeja se vuelve foto; pasa a puntos de imprenta, se desarma, se arma y al final se la lleva el viento y queda el nombre."></a>
</p>

Cada diseño es un archivo de texto `.mgs`. MagnoAiDesign lo lee y saca la imagen, el PDF, el SVG o el video. Es gratis y corre en Linux de 64 bits.

## Empezar

La idea es ir rápido: la IA escribe el archivo y vos decidís cómo queda. Escogé según la IA que usás.

### Tu IA trabaja en tu computadora

Es el camino más corto, y sirve con Claude Code o Grok Build. Pedile que instale el repo y decile qué querés:

```
Instalá este repo y leé guias/REGLAS.md y LENGUAJE.md: https://github.com/MagnoSystemSemantics/magnoaidesign-publico
Después haceme un cartel para mi sastrería. Abrimos de lunes a sábado, de 8 a 5.
```

### Tu IA solo conversa

Sirve con ChatGPT, Gemini o Grok en el navegador. Pasale dos archivos de este repo, [`LENGUAJE.md`](LENGUAJE.md) y [`guias/REGLAS.md`](guias/REGLAS.md), y pedile el `.mgs`:

```
Leé estos dos archivos y escribime un .mgs para un cartel de mi sastrería.
Abrimos de lunes a sábado, de 8 a 5. Mi foto se llama sastreria.jpg.
```

[Bajá el repo](#lo-editás-vos), guardá ahí lo que te dé como `cartel.mgs`, junto a tu foto, y sacá la imagen:

```bash
./bin/magnoaidesign render cartel.mgs -o cartel.png
```

Si el programa marca un error, copiáselo a la IA y pedile que lo corrija.

### Lo editás vos

El `.mgs` se abre en cualquier editor de texto. Bajá el repo y sacá tu primera imagen:

```bash
git clone https://github.com/MagnoSystemSemantics/magnoaidesign-publico
cd magnoaidesign-publico
./bin/magnoaidesign render ejemplos/estilos/objeto.mgs -o radio.png
```

Cambiale una palabra o un color a `objeto.mgs` y corré lo mismo otra vez.

## Qué darle a tu IA

Contale la idea que querés: para quién es, dónde se va a ver y qué tiene que decir.

Pasale también las imágenes que querés usar, como fotos de tu negocio, tu logo o diseños que te gusten. Una foto tomada con el teléfono sirve. Los precios, las fechas y el teléfono dáselos tal como van a salir.

Si no le das fotos o archivos, la IA va a buscar unos con licencia para usarlos, y te va a decir el nombre del autor y de dónde salió cada uno.

Si preferís que ella elija, decile «buscá y elegí vos». Va a buscar fotos y diseños, va a escribir muchas propuestas y el azar va a decidir cuál se hace.

Cuando busque en Google, puede salir una prueba para comprobar que hay una persona. La IA te va a avisar para que la pases en el navegador, y después sigue.

Al final revisá los datos y pedile los cambios con tus palabras: «más grande el precio», «poné otra foto».

Leé las [reglas](guias/REGLAS.md) y [el lenguaje](LENGUAJE.md) antes de empezar.

## Cómo lo hacemos nosotros

1. Buscamos fotos, grabados, mapas y música antes de dibujar. En las reglas está [dónde buscamos](guias/REGLAS.md#1-busca-afuera-antes-de-dibujar).
2. Escogemos tres colores antes de la primera línea y los usamos en toda la pieza.
3. La IA escribe el archivo, mira la imagen y pide los avisos. Ahí sale en qué segundo algo se tapa o no da tiempo a leerlo, y lo corrige:

   ```
   $ magnoaidesign linea-tiempo pieza.mgs

   AVISOS
     ⚠   8.21  «traé la cartilla de vacu» se ve 0.8 s (para 8 palabra(s) hace falta ≈2.8 s)
     ⚠   8.96  «vacunas gratis» y «traé la cartilla de vacu» se superponen
   ```

4. Vemos la pieza a tamaño real. Revisamos que la foto sea del mismo tema que el título, que se lea en un teléfono y que el video tenga final.

Lo que corregimos queda anotado en las [reglas](guias/REGLAS.md) y en los [principios de animación](guias/ANIMACION.md).

## Así se hizo la abeja de arriba

<a href="guias/ABEJA.md"><img src="imagenes/abeja-pasos.webp" width="100%" alt="Cuatro pasos: la foto de la abeja, la foto vista por la forma de las letras, el acercamiento al ojo y la foto desarmada en pedacitos."></a>

Es una sola foto. Las letras son una ventana por donde se ve, la cámara se aleja, y dos renglones la pasan a puntos de imprenta y a pedacitos:

```
imagen src="assets/abeja-lejos.jpg" ancho=1280 {
    cuadritos tamaño=13 fin="1.8s" lejos=620
}
```

Se puede ver [cómo se hace en 29 segundos](videos/comosehace.mp4), leer [los cuatro pasos con su código](guias/ABEJA.md) o abrir [el archivo completo](ejemplos/portada/abeja.mgs).

## Cambiás una palabra y cambia el diseño

<a href="ejemplos/portada/miel.mgs"><img src="imagenes/cambiar.webp" width="100%" alt="A la izquierda el texto del cartel, a la derecha el cartel de miel. Café cambia a azahar, el fondo naranja a verde, y cambian el precio y el mes."></a>

A la izquierda está el archivo y a la derecha lo que sale de él.

## De una lista, una etiqueta para cada frasco

<a href="ejemplos/portada/etiqueta.mgs"><img src="imagenes/lista.webp" width="100%" alt="Una lista de ocho mieles a la izquierda y a la derecha sus ocho etiquetas, cada una con su color, su lugar y su código QR."></a>

```bash
./bin/magnoaidesign pdf ejemplos/portada/etiqueta.mgs \
  --datos ejemplos/portada/miel.json -o etiquetas.pdf
```

La etiqueta se diseña una vez, y de la lista entran la flor, el lugar y el número de cada frasco.

Un diploma es el mismo caso: el diseño se repite y solo cambia el nombre del alumno. Con la lista del curso salen todos en un PDF. Si los nombres ya están en un sistema, [él mismo los puede pedir](guias/INTEGRAR.md).

## Videos

<p align="center">
  <a href="videos/ultimo.mp4"><img src="imagenes/ultimo.webp" width="32%" alt="De noche, un corredor con la pierna vendada entra cojeando a un estadio, hecho en 3D."></a> <a href="videos/pelota.mp4"><img src="imagenes/pelota.webp" width="32%" alt="Un reloj, un huevo frito, una rueda, una pizza, una pelota y la luna, siempre redondos en el mismo lugar."></a> <a href="videos/reloj.mp4"><img src="imagenes/reloj.webp" width="32%" alt="El reloj de la catedral de Florencia, con su aguja dorada dando la vuelta al revés."></a>
</p>

### El último

John Stephen Akhwari corrió la maratón de México 1968 y entró al estadio con la pierna vendada. El estadio, la gente y la cámara son 3D escrito en un `.mgs`. Dura 56 segundos. Podés [ver el video](videos/ultimo.mp4) y [abrir su archivo](ejemplos/videos/ultimo/ultimo.mgs).

### La pelota de la cuadra

La cuadra junta monedas para comprar otra pelota. En cada corte aparece algo redondo en el mismo punto de la pantalla. Dura 43 segundos. Podés [ver el video](videos/pelota.mp4) y [abrir su archivo](ejemplos/videos/pelota/pelota.mgs).

### El reloj al revés

El reloj de la catedral de Florencia camina para el otro lado, y el video cuenta por qué. La aguja se recortó de la foto para que diera la vuelta. Dura 44 segundos. Podés [ver el video](videos/reloj.mp4) y [abrir su archivo](ejemplos/videos/reloj/reloj.mgs).

## 24 estilos

Tocá cualquiera para ver el texto con que está hecho.

### Fotos

Un objeto, blanco y negro con un color, sin fondo, en orden desde arriba, de archivo, una textura, de microscopio, de satélite y pasada a puntos de imprenta.

<p>
  <a href="ejemplos/estilos/objeto.mgs"><img src="imagenes/estilos/objeto.webp" width="33.3%" alt="Un tubo de radio encendido: ¿Me copia?"></a><a href="ejemplos/estilos/blanconegro.mgs"><img src="imagenes/estilos/blanconegro.webp" width="33.3%" alt="Un trompo rojo en blanco y negro: Gana el que se duerme"></a><a href="ejemplos/estilos/recorte.mgs"><img src="imagenes/estilos/recorte.webp" width="33.3%" alt="Un disco de vinilo sin fondo: Sábado 9"></a><a href="ejemplos/estilos/orden.mgs"><img src="imagenes/estilos/orden.webp" width="33.3%" alt="Herramientas en orden: También le afilamos el machete"></a><a href="ejemplos/estilos/archivo.mgs"><img src="imagenes/estilos/archivo.webp" width="33.3%" alt="Un lago en 1910; la barca es el punto de la i de isla"></a><a href="ejemplos/estilos/textura.mgs"><img src="imagenes/estilos/textura.webp" width="33.3%" alt="Un vitral: A mediodía se prende solo"></a><a href="ejemplos/estilos/microscopio.mgs"><img src="imagenes/estilos/microscopio.webp" width="33.3%" alt="Un meteorito al microscopio que parece luna: Esto cayó del cielo"></a><a href="ejemplos/estilos/satelite.mgs"><img src="imagenes/estilos/satelite.webp" width="33.3%" alt="Dunas desde satélite: Riéguelo como llueve aquí, casi nunca"></a><a href="ejemplos/estilos/puntos.mgs"><img src="imagenes/estilos/puntos.webp" width="33.3%" alt="Pescados en puntos de dos tintas: Salió hoy"></a>
</p>

### Museo y biblioteca

Un mapa, una lámina de ciencia, un cuadro, un grabado, un dibujo técnico y una silueta.

<p>
  <a href="ejemplos/estilos/mapa.mgs"><img src="imagenes/estilos/mapa.webp" width="33.3%" alt="Una flor con pétalos de mapa de Tegucigalpa: De la montaña al mercado"></a><a href="ejemplos/estilos/lamina.mgs"><img src="imagenes/estilos/lamina.webp" width="33.3%" alt="Medusas de Haeckel: se miran, no se tocan"></a><a href="ejemplos/estilos/pintura.mgs"><img src="imagenes/estilos/pintura.webp" width="33.3%" alt="La palabra función detrás de los árboles de un cuadro de Rousseau"></a><a href="ejemplos/estilos/grabado.mgs"><img src="imagenes/estilos/grabado.webp" width="33.3%" alt="Una bicicleta antigua: 80 kilómetros de subida"></a><a href="ejemplos/estilos/dibujo.mgs"><img src="imagenes/estilos/dibujo.webp" width="33.3%" alt="Una prensa antigua en blanco sobre azul: Letra por letra"></a><a href="ejemplos/estilos/silueta.mgs"><img src="imagenes/estilos/silueta.webp" width="33.3%" alt="Un perfil repetido como eco: una canta, el pueblo contesta"></a>
</p>

### Trazo, letra y movimiento

Papel cortado, video, íconos, letras cosidas, un jarrón con su propio archivo encima, una sola línea, formas planas, solo letras y 3D.

<p>
  <a href="ejemplos/estilos/papel.mgs"><img src="imagenes/estilos/papel.webp" width="33.3%" alt="Una abeja al fondo de un panal de papel cortado"></a><a href="ejemplos/estilos/video.mgs"><img src="imagenes/estilos/video.webp" width="33.3%" alt="Lava en movimiento detrás de la palabra cerca"></a><a href="ejemplos/estilos/garabatos.mgs"><img src="imagenes/estilos/garabatos.webp" width="33.3%" alt="Una tabla de oculista borrosa que se aclara dentro de unos lentes"></a><a href="ejemplos/estilos/letrasobjeto.mgs"><img src="imagenes/estilos/letrasobjeto.webp" width="33.3%" alt="La palabra libro cosida con hilo y aguja"></a><a href="ejemplos/estilos/captura.mgs"><img src="imagenes/estilos/captura.webp" width="33.3%" alt="Un jarrón de barro con el texto de su archivo escrito"></a><a href="ejemplos/estilos/linea.mgs"><img src="imagenes/estilos/linea.webp" width="33.3%" alt="Una equilibrista dibujada con el mismo trazo que la cuerda"></a><a href="ejemplos/estilos/ilustracion.mgs"><img src="imagenes/estilos/ilustracion.webp" width="33.3%" alt="Una torre de sombreros: uno para cada cabeza"></a><a href="ejemplos/estilos/letras.mgs"><img src="imagenes/estilos/letras.webp" width="33.3%" alt="Un mar hecho con la palabra ola"></a><a href="ejemplos/estilos/objeto3d.mgs"><img src="imagenes/estilos/objeto3d.webp" width="33.3%" alt="El número 42 hecho de bloques"></a>
</p>

Algunas fotos de estos estilos entran ya recortadas. El programa también lo hace: `quitar-fondo` y `transparentar` para las fotos, `semitono` para los puntos de imprenta y `torno` para un jarrón, [que además gira](ejemplos/efectos/jarron.mgs).

## Qué hay en cada carpeta

| Carpeta | Qué trae |
|---|---|
| [`bin`](bin) | El programa, ya compilado y listo para usar. |
| [`guias`](guias) | Cómo lo hacemos: reglas, documentos, animación, efectos y conexión con otros sistemas. |
| [`ejemplos`](ejemplos) | El archivo de cada pieza de esta página, para abrirlo y cambiarlo. |
| [`biblioteca`](biblioteca) | Letras, fotos, íconos y texturas, con los créditos de sus autores. |
| [`herramientas`](herramientas) | Ayudas opcionales en Python: medir el ritmo de una canción, saber en qué segundo se dice cada palabra y estudiar cómo está editado un video. Las dos primeras pasarán al programa. |

## Los comandos de todos los días

| Para | Se escribe |
|---|---|
| Una imagen | `magnoaidesign render pieza.mgs -o pieza.png` |
| Un video (con `ffmpeg`) | `magnoaidesign render pieza.mgs -o pieza.mp4` |
| Un PDF | `magnoaidesign pdf pieza.mgs -o pieza.pdf` |
| Traer un SVG o un Lottie para cambiarlo | `magnoaidesign traer icono.svg` |
| Un SVG para Figma o Inkscape | `magnoaidesign svg pieza.mgs -o pieza.svg` |
| Ver los cambios mientras escribís | `magnoaidesign vigilar pieza.mgs` |
| Sortear tus propuestas | `magnoaidesign azar listas.txt` |
| Un número del 1 al 24 | `magnoaidesign azar 24` |
| Revisar antes de entregar | `magnoaidesign validar pieza.mgs` |
| Saber en qué segundo algo se sale o se tapa | `magnoaidesign linea-tiempo pieza.mgs` |

Para escribirlo así, sin `./bin/`, copiá el programa a `/usr/local/bin`.

## Guías

Elige la guía de herramientas según el tipo de pieza que vas a crear (cada una trae todo lo necesario para ese caso y enlaces opcionales a las demás):

- [Herramientas para diseño gráfico](guias/DISENO.md): carteles, portadas, posts, imágenes (PNG/JPG/WebP) y SVG editable.
- [Herramientas para PDF y documentos](guias/PDF.md): facturas, diplomas, constancias, reportes, tablas, QR y lotes con datos.
- [Herramientas para video y animación](guias/VIDEO.md): MP4, WebM, GIF, movimiento, cámara, audio, subtítulos y 3D.

Guías de apoyo opcionales:
- [Reglas para diseñar](guias/REGLAS.md): de dónde sacar material, azar real, redacción y qué revisar.
- [El lenguaje completo](LENGUAJE.md): referencia completa de `.mgs` en un solo archivo.
- [Documentos con datos (ejemplos)](guias/DOCUMENTOS.md): ejemplos paso a paso de facturas, reportes y tablas.
- [Conectarlo a un sistema](guias/INTEGRAR.md): desde Node, Python o PHP.
- [Efectos](guias/EFECTOS.md): fotos que se arman, tinta, telas que ondean y luz.
- [La abeja, paso a paso](guias/ABEJA.md): la portada, con su código.
- [Animación](guias/ANIMACION.md): los 12 principios de movimiento, con su receta.

## Quién lo hizo

¡Hola! Esto lo hizo [Magno Systems Semantics](https://magnosemantics.com), una marca hondureña que hace sistemas para negocios.

Contacto y redes: [labs@magnosemantics.com](mailto:labs@magnosemantics.com) (herramientas), [systems@magnosemantics.com](mailto:systems@magnosemantics.com) (sistemas), y TikTok [@magnosemantics.labs](https://www.tiktok.com/@magnosemantics.labs) y [@magnosemantics.systems](https://www.tiktok.com/@magnosemantics.systems).

Lo que hagas con el programa es tuyo, también para vender: [licencia](LICENCIA.md) y [licencias de terceros](LICENCIAS-DE-TERCEROS.txt).
Los negocios, nombres y precios de esta página son de ejemplo. El vitral es una foto de Karla Kaulfuss ([CC BY 2.0](https://creativecommons.org/licenses/by/2.0/)) y el trompo, de Museums Victoria ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), los dos retocados. Las demás imágenes son de dominio público o CC0: [créditos de los estilos](ejemplos/estilos/CREDITOS.md) y [de la portada](ejemplos/portada/CREDITOS.md). Las fotos del reloj son de Zairon ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), retocadas. La música es de Axletree ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) en la pelota y de The Geneva Camerata ([CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)) en el reloj. Las tomas de video son de Pexels y Mixkit: [créditos de los videos](ejemplos/videos/CREDITOS.md).
