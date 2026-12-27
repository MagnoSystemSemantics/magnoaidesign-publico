# La abeja, paso a paso

La portada dura 22 segundos y sale de una sola foto. Cada paso se puede probar solo: guarda el código en `ejemplos/portada/prueba.mgs` y corre

```bash
./bin/magnoaidesign render ejemplos/portada/prueba.mgs -o prueba.png
```

[El video con los pasos](../videos/comosehace.mp4) dura 29 segundos y también es un `.mgs`: está en [`ejemplos/videos/comosehace`](../ejemplos/videos/comosehace/comosehace.mgs).

![Los cuatro pasos](../imagenes/abeja-pasos.webp)

## 1. La foto

Es una abeja fotografiada pelo por pelo en un laboratorio de Estados Unidos, y es de dominio público. El fondo se bajó a negro puro para que se una con el lienzo.

```
lienzo 1280 720 fondo="#000000"
imagen src="assets/abeja-lejos.jpg" ancho=1280 { ajuste brillo=1.2 }
```

## 2. Las letras son una ventana

`mascara` deja ver la foto solo donde hay letra. Las letras no tienen color propio: es el de la abeja, más claro para que se lean. Son 108 renglones de archivos `.mgs` de verdad y están en [`assets/letras.txt`](../ejemplos/portada/assets/letras.txt). Aquí va con tres:

```
lienzo 1280 720 fondo="#000000"
grupo {
    mascara { texto "lienzo 1280 720\nimagen abeja.jpg\ntexto MagnoAiDesign" x=60 y=180 { fuente "IBM Plex Mono" peso=500 tamaño=110 } }
    imagen src="assets/abeja-lejos.jpg" ancho=1280 { ajuste brillo=2.3 }
}
```

Con otra foto se cambia el nombre en `src`. Si sale apagada, sube `saturacion` en el mismo `ajuste`: a una abeja verde del mismo laboratorio la dejamos en 3, porque en 0.9 salía casi gris.

## 3. La cámara

Todo va dentro de un `grupo` con una `camara`. `mira` es el punto de la foto que queda en el centro y `aumento`, de qué tamaño se ve. Empieza catorce veces más grande, pegada al renglón que dice MagnoAiDesign, y se aleja hasta que se ve la abeja. Para verlo moverse, saca `prueba.mp4`:

```
lienzo 1280 720 fondo="#000000" duracion="3s" fps=20
grupo {
    camara {
        clave "0s" mira="847,510" aumento=14
        clave "3s" mira="822,474" aumento=0.75
    }
    imagen src="assets/abeja-lejos.jpg" ancho=1280
}
```

La cámara de la portada completa son seis claves: tres segundos pegada al nombre, se aleja hasta la abeja y se arrima un poco para el final. El nombre va además en una capa aparte, encima de su propio renglón: al principio se ve solo y se apaga cuando entran las demás letras.

## 4. Los efectos

La foto se desarma y se vuelve a armar:

```
lienzo 1280 720 fondo="#000000" duracion="2s" fps=20
imagen src="assets/abeja-lejos.jpg" ancho=1280 { cuadritos tamaño=13 fin="1.8s" lejos=620 }
```

Para terminar, que se haga polvo y se la lleve el viento:

```
lienzo 1280 720 fondo="#000000" duracion="2.5s" fps=20
imagen src="assets/abeja-lejos.jpg" ancho=1280 { cuadritos tamaño=6 lejos=900 viento=-52 desde-x=0 fin="2.4s" desarmar=#true }
```

O pasa a puntos de imprenta, con los dos colores de la portada:

```
lienzo 1280 720 fondo="#000000"
imagen src="assets/abeja-lejos.jpg" ancho=1280 { ajuste brillo=1.8 contraste=1.15; semitono tamaño=11 angulo=30; filtro "duotono" sombra="#000000" luz="#ffb84a" }
```

## El final es el principio

El viento se lleva la abeja y queda el título. El título se va al centro y cambia de letra con dos `revelar`: uno lo borra y el otro escribe el renglón del principio. El último cuadro es igual al primero, y así la portada se repite de corrido.

El archivo completo es [`abeja.mgs`](../ejemplos/portada/abeja.mgs). Son 125 renglones, con todo y letras; se cambian ahí mismo los tiempos, los puntos de la cámara o el texto.
