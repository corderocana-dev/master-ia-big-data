# Clasificación · Mortalidad por insuficiencia cardiaca

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/corderocana-dev/master-ia-big-data/blob/main/02-machine-learning/clasificacion/insuficiencia-cardiaca/clasificacion_insuficiencia_cardiaca.ipynb)

Comparativa de clasificadores para predecir si un paciente con insuficiencia cardiaca fallece durante el seguimiento, a partir de 12 variables clínicas.

**Qué hago**
- Partición estratificada y `class_weight="balanced"`, porque el dataset está desbalanceado (68 % / 32 %).
- Modelos: regresión logística, LDA, QDA, SVC y árboles de decisión (Gini y Entropy).
- Ajuste de hiperparámetros con Grid Search y selección del modelo por validación cruzada (k = 5).
- Análisis de una **fuga de información** que explica el acierto casi perfecto del árbol.

**Resultados (accuracy en validación cruzada, k = 5)**

| Modelo | Con todas las variables | Sin `tension` ni `fumador` |
|---|---|---|
| Árbol de decisión (Grid Search) | 0,98 | 0,67 |
| SVC (Grid Search) | 0,84 | 0,74 |
| **LDA** | 0,84 | **0,78** |
| Regresión logística | 0,79 | 0,75 |
| *Referencia: predecir siempre "sobrevive"* | *0,68* | *0,68* |

> **Fuga de información:** cada valor de `tension` y de `fumador` corresponde solo a pacientes que sobreviven o solo a pacientes que fallecen, así que esas dos columnas contienen la respuesta. Con ellas el árbol roza el 100 %; sin ellas, el mejor modelo es LDA con un 78 %, que es el rendimiento realista.

<p align="center">
  <img src="img/correlaciones.png" width="45%">
  <img src="img/fuga_de_informacion.png" width="53%">
</p>

**Tecnologías:** pandas · scikit-learn · Matplotlib

**Datos:** `historial_clinico.csv`, versión adaptada del *Heart Failure Clinical Records* (UCI).
