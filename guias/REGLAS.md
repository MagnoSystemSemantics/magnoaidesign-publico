# Reglas para diseñar

Para diseñar carteles, documentos, videos y piezas con `magnoaidesign`. Se leen antes de empezar y se repasan antes de entregar.

Guías de herramientas según el tipo de pieza (elige solo la que corresponde a tu trabajo):
- [Diseño gráfico (PNG, JPG, WebP y SVG)](DISENO.md): carteles, portadas, posts e imágenes fijas.
- [PDF y documentos con datos](PDF.md): facturas, diplomas, constancias, reportes y lotes.
- [Video, animación, audio y 3D](VIDEO.md): MP4, WebM, GIF, movimiento, subtítulos y 3D.

Guías de apoyo opcionales: [El lenguaje completo](../LENGUAJE.md), [Animación](ANIMACION.md), [Documentos](DOCUMENTOS.md) y [Efectos](EFECTOS.md).

## 1. Busca afuera antes de dibujar

**No diseñes solo con lo que ya sabes hacer.** Quien repite su costumbre entrega siempre la misma pieza.

**Primero, lo que trae la persona.** Pídele la idea que quiere y las imágenes que quiere usar, además de los datos que falten: para quién es, dónde se va a ver y qué texto, precios, fechas o teléfonos lleva (no inventes datos). Si prefiere que busques o elijas tú, busca como dice aquí y decide con el azar (regla 2).

1. Mira al menos una docena de trabajos reales del tema y de otros temas. Si puedes, **con un navegador de verdad**: se ven a su tamaño, con su movimiento y su contexto; una lista de resultados no alcanza.
2. Escribe qué hace cada uno (tamaños, márgenes, colores, cómo entra la foto) y usa la técnica. **No copies la pieza.**
3. **Busca también directo en Google**, en Imágenes y en la web, con un navegador de verdad. Escribe lo que buscas como lo diría la gente del lugar.
   Si sale un captcha, detente y pídele a la persona que lo pase: «Google pide comprobar que hay una persona. Pásalo en el navegador y avísame». Después sigue.
4. Junta material real antes de abrir el `.mgs`: fotos, video, SVG, texturas, letras, sonido.

| Qué | Dónde hay con licencia clara |
|---|---|
| Fotos | Openverse, Wikimedia Commons, Flickr (filtro Creative Commons), Unsplash, Pexels |
| Láminas y grabados antiguos | The Met, Rijksmuseum, Biodiversity Heritage Library, Wikimedia Commons |
| Video | Pexels, Internet Archive, Wikimedia Commons |
| Íconos y dibujos SVG | Lucide y Mega Doodles (ya vienen en `biblioteca/svg`), Tabler Icons, SVG Repo |
| Letras | Google Fonts, Fontsource (varias vienen en `biblioteca/fuentes`) |
| Música y sonidos | Freesound, Free Music Archive, Wikimedia Commons |

- Google muestra imágenes de todo tipo de dueños. Sirven para ver ideas; para usar una en la pieza, abre su página y revisa si se puede.
- Revisa la licencia de **cada** archivo, no la del sitio, y anota autor, licencia y enlace en un `CREDITOS.md`. Con CC BY el crédito se ve en la pieza.
- Lo mejor es material propio: una foto con el teléfono del lugar real gana a cualquier banco de imágenes. Por eso se pregunta antes de diseñar:
  «¿Tienes una foto que quieras usar para este diseño?».
- Si no hay foto, deja el espacio marcado «FOTO REAL». No inventes una ni pongas cara de catálogo.
- Un SVG o un Lottie entra con `incluir "dibujo.svg"`; una imagen se pasa a trazos con `magnoaidesign calcar`.

## 2. Que decida el azar, no la costumbre

**Lo que la persona ya decidió no se sortea.** El azar es para lo que te dejó elegir a ti: todo, si te dijo «elige tú», o solo lo que falta.

Antes de dibujar, escribe tus propuestas para esta pieza en un archivo: **20 o más de cada cosa**, y ninguna de las que propusiste la vez pasada.

```text
# paletas
fondo #f3ead7, tinta #1d2b24, fuerte #c8502d
fondo #10222e, tinta #f1e9da, fuerte #e2b33c
… hasta 20 o más

# fotos
las manos de quien amasa, de cerca, con harina
la fila en la puerta antes de que abran
… hasta 20 o más
```

Y así con lo que haya que decidir: tema, composición, material, letras, movimiento. Después se sortea:

```bash
magnoaidesign azar listas.txt
```

Sale una de cada lista, con su número. Eso es lo que se hace.

- Con menos de 20 en una lista, no sortea. Si una propuesta ya estuvo en otra pieza, dice cuál y hay que cambiarla.
- Las mismas listas dan siempre lo mismo: no vale tirar hasta que salga lo de costumbre. Si lo que salió no le sirve al mensaje, `--otra` tira de nuevo sin eso.
- Las fotos de la lista son ideas de qué buscar, o fotos que ya encontraste. No se reusa la de una pieza anterior; solo se repiten los logos.
- **La marca manda:** si tiene colores y letras, esos quedan, y se sortea lo demás.
- Copia en un comentario del `.mgs` lo que salió.

Para un número suelto, `magnoaidesign azar 24` da uno del 1 al 24.

**De dónde sale.** El reloj de una PC lo marca un cristal de cuarzo que vibra. El programa mide 40,000 veces cuánto tarda un trabajito: las diferencias,
de nanosegundos, cambian con el calor y con lo que la máquina esté haciendo. Las junta con el azar de Linux y de ahí sale el número.
El `azar(i)` que va dentro de una cuenta es otra cosa: para el mismo número da siempre lo mismo, y así un video no tiembla de un cuadro a otro.

## 3. Un proyecto, un archivo

```kdl
parametros marca="Café Ejemplo"
pieza "post" {
    lienzo 1080 1080
    texto "{{marca}}" x=80 y=80
}
pieza "historia" {
    lienzo 1080 1920 duracion="6s"
    texto "{{marca}}" x=80 y=300 { entra "sube" }
}
```

Lo que está fuera de las piezas es común. `render`, `pdf` y `svg` hacen todas (`proyecto-post.png`…); con `--pieza post`, una. No dejes `final2`, `final-bueno` ni
versiones sueltas: el archivo se corrige, y la versión anterior la guarda git.

## 4. Qué evitar

- Degradado morado a azul, brillos, vidrio esmerilado, manchas de color flotando.
- Todas las esquinas redondas. Píldoras y circulitos con ícono.
- Una etiqueta chiquita en mayúsculas encima de cada título.
- Enlaces o datos en fila separados con puntitos («Inicio · Videos · Guías»).
- Cada párrafo abre con una frase en negrita que lo resume.
- Tres tarjetas iguales en fila. Todo centrado. Todo del mismo tamaño.
- Rayitas decorativas que no separan nada.
- Títulos en pregunta y frases vacías («lleva tu negocio al siguiente nivel»).
- Personas de catálogo sonriéndole a una computadora.
- La misma receta de la pieza anterior.
- Golpecitos a un ritmo: marimba saltarina, o un pop, clic o «whoosh» en cada cosa que entra. La música se escoge por el tema del video y el silencio también cuenta.
- La voz de lector automático o de anuncio. Si hay narración: persona, edad, acento y tono descritos, frases cortas y pausas.
- Titulares gigantes en negrita y mayúsculas encima de cada escena. Si una voz ya lo dice, basta letra delgada y chica que la siga.

## 5. Lo que sí

- **Una cosa manda.** Si se achica la pieza al 15 % y el mensaje no se entiende, falla.
- **Los colores se eligen antes de dibujar:** uno de fondo, uno de texto y uno de acento. Se escriben arriba del archivo y no entra otro. En un documento o
  un video de varias escenas son los mismos de principio a fin; no uno por hoja.
- **Lo del mismo nivel va igual.** Si tres franjas valen lo mismo, las tres son video o las tres son foto, con el mismo movimiento y el color emparejado (`ajuste sombras= calidez=`).
- El acento marca lo importante (el dato que cambia, el primero de la lista), no adorna. El resto del color lo ponen las fotos.
- Dos letras como mucho. Texto normal con contraste de 4.5 a 1.
- Márgenes y espacios de una sola escala (8, 16, 24, 32, 48, 64…).
- Datos concretos: precio, hora, lugar, número. Nada inventado que parezca real: en pruebas, que se note que es de prueba.
- Escribe como habla la gente de ahí.
- Nada de texto sobre caras.
- El logo se usa como viene: no se deforma, no se recolorea, no se rehace.

## 6. Redacción para carteles, piezas y documentos

- Escribe en afirmativo («Son opcionales», «Incluye envío») y pon la acción antes que la causa («Revisa la pieza antes de exportar porque así ves los márgenes reales»).
- Usa futuro para lo que ocurrirá («Se abrirá el lunes», «Te escribiremos al confirmar») y pasado para lo que ya ocurrió.
- Da datos concretos (precio, hora, lugar, número) con el habla real del lugar; deja fuera frases de anuncio, preguntas retóricas vacías y remates con moraleja.
- Cada frase aporta un dato, una acción o una hora: si al quitarla el mensaje queda igual, sobra.

## 7. Movimiento

- Los 12 principios de la animación, con su receta en `.mgs`: [ANIMACION.md](ANIMACION.md). Peso, anticipación, frenar suave y que nada se detenga todo junto.
- Una idea por pantalla. Tiempo para leer: 1 s más 0.35 s por palabra.
- Que las cosas **se transformen** en vez de aparecer y quedarse quietas: el dato se vuelve fila, la fila se vuelve total.
- Cortes y entradas en los golpes de la música: `herramientas/ritmo.py` los mide y `magnoaidesign linea-tiempo` avisa lo que cae fuera, lo que se sale y
  lo que no da tiempo a leer. Se corre **antes** de exportar.
- Dentro de una `pista`, las claves de `x` e `y` son la posición de cada capa. Para mover una escena entera, métela en un `grupo` y anima el grupo.

## 8. Antes de entregar

- Guarda lo nuevo en `piezas/<nombre>/` y deja intactos `ejemplos/` y `biblioteca/`.
- Corre `validar`, `alinear` y `linea-tiempo` (en videos) hasta resolver los avisos.
- Revisa la imagen exportada a tamaño real y entrega los créditos y licencias de cada foto o archivo usado.

```bash
magnoaidesign validar pieza.mgs
magnoaidesign alinear pieza.mgs
```
