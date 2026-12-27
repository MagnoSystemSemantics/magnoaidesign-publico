# Efectos

Se escriben dentro de la capa, en una línea. Sirven en fotos, textos, formas y grupos enteros, y se pueden juntar varios.
Los que llevan `inicio=` y `fin=` necesitan un lienzo con `duracion=`. Antes de `inicio` la capa no se ve; después de `fin` queda entera.

## Que la capa aparezca

| Para que… | Se escribe |
|---|---|
| se arme con pedacitos que llegan volando | `cuadritos fin="4s"` |
| la descubra una línea | `revelar "derecha" fin="1s"` (también `izquierda`, `arriba`, `abajo`) |
| se abra desde un punto | `revelar "circulo" desde-x=0.5 desde-y=0.5 fin="1s"` |
| gire como la aguja de un reloj | `revelar "reloj" fin="2s"` |
| se abra en tiras | `revelar "persianas" tamaño=80 fin="1s"` |
| se extienda como tinta en papel | `revelar "mancha" tamaño=160 suave=0.05 fin="3s"` |
| se dibuje a mano | `trazar fin="2s"` (formas, iconos y garabatos) |
| entre de un lado, crezca o gire | `entra "sube" dura="0.5s"` |
| salga letra por letra | `escalonar cada="0.05s"` (textos) |

Con `desarmar=#true`, `cuadritos` y `revelar` van al revés: la capa se va. Con `viento=` los cuadritos se van todos para el mismo lado, como polvo. Sirve para cerrar una pieza, como en [el video de la abeja](../ejemplos/videos/comosehace/comosehace.mgs):

```
cuadritos tamaño=6 lejos=900 viento=-52 desde-x=0 fin="1.8s" desarmar=#true
```

## Que se mueva

| Para que… | Se escribe |
|---|---|
| ondee como una tela | `onda altura=12 largo=300 velocidad=0.6` |
| ondee como una bandera en su asta | `onda altura=26 largo=430 fija=#true` |
| se acerque o se aleje | `camara { clave "0s" mira="300,200" aumento=6; clave "3s" mira="640,360" aumento=1 }` en un `grupo` |
| recorra un camino | `seguir d="M 100 900 C 400 700 700 1000 980 850" fin="3s"` |

## Que sea de puntos

| Para que… | Se escribe |
|---|---|
| una foto sin fondo se vuelva puntos | `puntos paso=9 luz=#true` |
| gire como un molde | `puntos paso=9 luz=#true color="#ffb52e" giro-final=360 fin="8s"` |
| una cuadrícula se doble sobre la figura | `puntos paso=24 malla=#true corre=0.4 color="#ffb52e"` |

Con `luz=#true` va sobre fondo oscuro; sin eso, sobre claro. El relieve sale de la silueta: una cara, un animal o un objeto entero se ven mejor que una foto con todo su fondo.

## Que cambie de aspecto

`semitono` (puntos de imprenta), `pintura` (acuarela), `grano`, `desenfoque`, `resplandor`, `filtro "duotono"`, `ajuste`.
`filtro "un-color" color="#b3202a"` deja un solo color y lo demás en gris. `transparentar "claro"` le quita el papel a un grabado y
`transparentar "oscuro"`, el fondo negro a una foto.
Para que fotos de cámaras distintas parezcan del mismo día: `ajuste sombras=1.5 calidez=0.1 saturacion=0.85`. `sombras` aclara lo oscuro
sin quemar lo claro y `calidez` va de -1 (azulado) a 1 (amarillento).
Todas sus medidas están en [el lenguaje](../LENGUAJE.md), en «Hijos de efecto».

## Una foto que se arma

```kdl
lienzo 1200 800 duracion="6s" fondo="#ffffff"
imagen src="foto.jpg" x=80 y=80 ancho=1040 {
    cuadritos tamaño=8 junta=0.8 lejos=420 desde-x=0.33 desde-y=0.36 gastado=0.9 fin="4s"
}
```

- `tamaño`: lado de cada cuadrito. Más chico se ve más fino y tarda más en dibujarse.
- `junta`: lo que queda abierto entre ellos, como en un mosaico de piedra. Con 0, la foto termina entera.
- `lejos`: desde dónde vienen.
- `desde-x`, `desde-y`: por dónde empieza, de 0 a 1. Ponlo en la cara o en lo que importa.
- `gastado`: cuántos faltan en la orilla.

Las partes transparentes de un PNG no llevan cuadritos.

## La luz sobre una foto

`iluminar` pasa una luz por encima de una foto quieta. Lo que mira hacia la luz se aclara, lo que mira para otro lado se oscurece, y así la foto se mueve sin ser video. Esta es una estela de Copán a oscuras: la luz entra de lado, como se alumbra una piedra tallada para leerla.

```
lienzo 900 1200 duracion="7s" fps=24 fondo="#0b0a09"
imagen src="biblioteca/fotos/copan-estela-1890-bn.jpg" ancho=900 {
    recorte x=345 y=545 ancho=540 alto=720
    filtro "duotono" sombra="#0b0a09" luz="#ffe6c2"
    iluminar ambiente=0.1 brillo=0.6 {
        clave "0s" x=-0.4 y=0.15 luz=0
        clave "1.5s" x=-0.1 y=0.2 luz=1.4
        clave "5s" x=1.1 y=0.3
        clave "7s" x=0.75 y=0.15
    }
}
```

- `x`, `y`: dónde está la luz, de 0 a 1 en el ancho y el alto de la foto. Con −0.4 o 1.4 queda afuera y alumbra de lado, que es donde más se nota el volumen.
- `luz`: su fuerza. `ambiente`: cuánto se ve donde la luz no llega; con 0.1 la foto queda casi a oscuras y con 1 queda como es.
- `brillo` y `color`: el reflejo. Súbelo en metal y bájalo en piedra, tela o piel.
- `relieve`: cuánto se marca el volumen. `alcance`: qué tan lejos llega la luz.

El volumen sale de la misma foto: lo claro se toma como más cerca. Un cielo blanco se enciende entero; recorta la foto a lo que tiene volumen. Para que sea exacto, pasa un `mapa=`, una imagen del mismo tamaño que la foto donde el rojo dice cuánto mira cada punto hacia la derecha y el verde cuánto mira hacia abajo (la mitad, 128, es de frente). Es un mapa de normales; si tu programa lo saca con el verde hacia arriba, invierte ese canal.

El azul del mapa marca lo que tiene luz propia: una pantalla, un rótulo, un foco. Se prende con `encendido` de 0 a 1 en las claves, y `corriente=0.5` le hace correr un pulso cada dos segundos. Si no usas ninguno de los dos, el azul no cuenta.

## Antes de usarlos

- Uno por escena. El efecto tiene que decir algo de la foto: el café se riega, la cortina del local sube.
- Deja la capa quieta por lo menos un segundo al terminar, para que se alcance a ver.
- Los efectos salen igual en imagen, video, PDF y SVG. En el PDF entran a 300 puntos por pulgada, listos para imprimir.

Ejemplos listos: `ejemplos/efectos/mosaico.mgs`, `bandera.mgs`, `cafe.mgs`, `pan.mgs`, `estela.mgs` y `jarron.mgs`, un objeto de torno con texto pegado que da la vuelta.
