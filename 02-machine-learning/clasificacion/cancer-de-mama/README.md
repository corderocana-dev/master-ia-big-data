# Clasificación · Diagnóstico de cáncer de mama

Dos modelos para clasificar tumores como **benignos o malignos** a partir de 30 medidas de las células (Breast Cancer Wisconsin).

**Naive Bayes** [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/corderocana-dev/master-ia-big-data/blob/main/02-machine-learning/clasificacion/cancer-de-mama/naive_bayes_cancer_mama.ipynb)

<p align="center">
  <img src="img/naive_bayes_exploracion.png" width="100%" alt="Exploración del dataset: diagnósticos, radio frente a área y textura">
</p>
<p align="center">
  <img src="img/naive_bayes_matriz_confusion.png" width="49%" alt="Matriz de confusión de Naive Bayes">
</p>

**kNN** [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/corderocana-dev/master-ia-big-data/blob/main/02-machine-learning/clasificacion/cancer-de-mama/knn_cancer_mama.ipynb)

<p align="center">
  <img src="img/knn_accuracy_segun_k.png" width="49%" alt="Accuracy en validación cruzada según el número de vecinos">
  <img src="img/knn_matriz_confusion.png" width="49%" alt="Matriz de confusión de kNN">
</p>

| Notebook | Modelo | Accuracy en test |
|---|---|---|
| `naive_bayes_cancer_mama.ipynb` | Naive Bayes gaussiano | 0,92 |
| `knn_cancer_mama.ipynb` | k vecinos más cercanos (kNN) | **0,96** |

**Qué hago**
- Limpieza: columnas sin valor predictivo, nulos y medidas imposibles (valores a cero).
- Partición estratificada 80/20 y escalado **después** de dividir, para evitar fuga de datos.
- En kNN: selección de atributos por correlación y búsqueda del mejor número de vecinos.
- Evaluación con informe de clasificación y matriz de confusión, y exportación de las predicciones.

**Tecnologías:** pandas · scikit-learn · Matplotlib · seaborn

**Datos:** `data.csv` (Breast Cancer Wisconsin Diagnostic, UCI).
