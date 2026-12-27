# Los 12 principios de la animación

Los publicaron Frank Thomas y Ollie Johnston, animadores de Disney, en *The Illusion of Life* (1981). En 1987 John Lasseter
explicó cómo pasarlos al 3D. Sirven igual para una letra, una foto o un personaje: hacen que lo que se mueve tenga peso.

Se repasan **antes de escribir las claves** y otra vez al ver el video.

| Principio | Qué pide | En un `.mgs` |
|---|---|---|
| 1. Estirar y encoger | Lo blando se estira con la velocidad y se aplasta al chocar. **El volumen no cambia**: si crece de un lado, se angosta del otro | `escala-x` × `escala-y` ≈ 1 (1.30 y 0.77) |
| 2. Anticipación | Antes de ir a un lado, un poquito hacia el contrario | una clave corta en contra, de 0.1 a 0.2 s |
| 3. Puesta en escena | Una sola idea se ve primero; lo demás se quita o espera | una entrada a la vez; `linea-tiempo` avisa lo que se tapa |
| 4. De pose a pose | Primero las poses clave; lo de en medio, después | escribir las `clave` importantes, verlas quietas con `render -t` y luego afinar |
| 5. Continuidad | Al frenar, unas partes siguen y llegan después. Nada se detiene de golpe todo junto | `cascada`, `escalonar`, `curva="resorte"`; en 3D, `vaiven` con otra fase |
| 6. Entradas y salidas lentas | Arranca y frena poco a poco | `curva="suave"`; al caer, `entrada`; al subir, `salida` |
| 7. Arcos | Lo vivo se mueve en curva; lo mecánico, en recta | `seguir d="M … C …"`; brazos y piernas con `pivote` |
| 8. Acción secundaria | Un gesto chico que apoya al principal y no le quita la mirada | la sombra que se junta al caer, la respiración |
| 9. Ritmo | La duración dice cuánto pesa: lo liviano reacciona rápido; lo pesado tarda | liviano 0.2–0.4 s; pesado 0.6–1 s |
| 10. Exageración | Empujar la pose para que se entienda, sin que todo exagere a la vez | subir el gesto principal y calmar el resto |
| 11. Dibujo con volumen | Peso, equilibrio y luz. Que el lado izquierdo no sea espejo del derecho | en 3D, `foco`, sombra en el suelo y poses desiguales |
| 12. Atractivo | Que dé gusto verlo: forma clara, gesto que se lee | silueta que se entienda en negro |

Un personaje quieto tampoco se congela: respira o se mece un poco.

## Una pelota que pesa

```kdl
lienzo 1080 1080 fondo="#fbf1dc" duracion="2.6s" fps=24
forma tipo="rect" y=860 ancho=1080 alto=220 color="#2b2140"
forma "pelota" tipo="circulo" x=440 y=120 ancho=200 alto=200 color="#e4572e" {
    clave "0s"    y=120 escala-x=1    escala-y=1
    clave "0.42s" y=560 escala-x=0.86 escala-y=1.16 curva="entrada"   // cae: se estira
    clave "0.5s"  y=683 escala-x=1.30 escala-y=0.77                   // choca: se aplasta
    clave "0.6s"  y=649 escala-x=0.90 escala-y=1.11
    clave "1.02s" y=330 escala-x=1    escala-y=1    curva="salida"    // sube y frena
    clave "1.4s"  y=652 escala-x=0.93 escala-y=1.08 curva="entrada"
    clave "1.47s" y=674 escala-x=1.16 escala-y=0.86                   // cada bote, más chico
    clave "1.58s" y=660 escala-x=1    escala-y=1
}
```

Una forma se aplasta desde su centro: al bajar la altura hay que bajar también `y`, para que no se despegue del suelo.

## Cuándo no estirar

- **El logo no se deforma.** Puede llegar con peso y frenar suave, sin aplastarse.
- **Una persona real o un tema serio** lleva peso, anticipación y respiración; no elástico de caricatura.
- **Texto para leer:** se mueve al entrar y después se queda quieto.
- Si todo rebota, nada pesa. Un rebote por escena alcanza.

Fuentes: [Twelve basic principles of animation](https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation) ·
[Principles of Traditional Animation Applied to 3D Computer Animation](https://education.siggraph.org/static/HyperGraph/animation/character_animation/principles/prin_trad_anim.htm)
