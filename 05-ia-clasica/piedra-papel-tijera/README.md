# IA para piedra, papel o tijera

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/corderocana-dev/master-ia-big-data/blob/main/05-ia-clasica/piedra-papel-tijera/piedra_papel_tijera.ipynb)

Estrategias para ganar a `ppt`, un programa que juega a piedra, papel o tijera, a partir de 1.000 partidas grabadas de 100 rondas cada una. El objetivo es descubrir su patrón de juego usando solo sus jugadas anteriores, sin hacer trampas.

**Qué hago**
- **Análisis previo de `ppt`:** frecuencias y transiciones entre jugadas. El orden de sus jugadas parece aleatorio.
- **Estrategia de historial fijo:** aprender qué jugada sigue a cada secuencia de L jugadas. Da un 80 % de victorias… pero solo con las mismas partidas con las que se construyó: es **sobreajuste**. Con 800 partidas de entrenamiento y 200 de prueba cae al nivel del azar.
- **Estrategia de frecuencia:** jugar contra la jugada que `ppt` más ha repetido en la partida.
- **Descubrir cómo genera `ppt` sus jugadas:** el reparto de jugadas por partida muestra que funciona como una **baraja de 100 cartas**: decide cuántas veces jugará cada opción y luego las baraja.
- **Estrategia de recuento de cartas:** razonamiento bayesiano (distribución hipergeométrica) para estimar qué le queda por jugar a `ppt` y elegir la jugada con mejor balance esperado.

**Resultados (200 partidas de prueba, no vistas)**

| Estrategia | Rondas ganadas | Rondas perdidas | Partidas ganadas |
|---|---|---|---|
| Jugar al azar | 33,0 % | 33,6 % | 45 % |
| Historial fijo (L = 11) | 33,5 % | 33,5 % | 47 % |
| Frecuencia en la partida | 36,1 % | 32,0 % | 58 % |
| **Recuento de cartas** | **36,2 %** | **30,2 %** | **72 %** |

<p align="center">
  <img src="img/partidas_ganadas.png" width="49%" alt="Partidas ganadas por cada estrategia">
  <img src="img/victorias_segun_L.png" width="49%" alt="Victorias según la longitud del historial, con las mismas partidas y con partidas no vistas">
</p>

**Tecnologías:** Python · NumPy · Matplotlib

**Datos:** `1000_partidas_ppt.npy`, las 1.000 partidas grabadas de `ppt`.
