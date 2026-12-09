# Red neuronal · Mortalidad por insuficiencia cardiaca

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/corderocana-dev/master-ia-big-data/blob/main/03-deep-learning/red-neuronal-clinica/red_neuronal_clinica.ipynb)

El mismo problema que la [práctica de clasificación](../../02-machine-learning/clasificacion/insuficiencia-cardiaca), resuelto ahora con una red neuronal densa.

**Qué hago**
- Análisis exploratorio, limpieza y codificación de las variables clínicas.
- Red neuronal con Keras: capas densas (32 → 16 → 1), *Dropout* y *EarlyStopping*.
- Validación cruzada de 5 folds sin fugas: el recorte de outliers y el escalado se ajustan solo con el entrenamiento de cada fold, y el *EarlyStopping* usa una validación interna, nunca el test.
- Análisis de una **fuga de información** en el dataset.
- Elección del umbral de decisión para detectar más fallecimientos.

**Resultado**

Con todas las variables la red acierta el 100 %, pero ese resultado no es real: las columnas `tension` y `fumador` contienen la respuesta (cada una de sus categorías corresponde solo a pacientes que sobreviven o solo a pacientes que fallecen). Con esas dos columnas solas también se llega al 100 %.

| Variables usadas | Accuracy media (5 folds) |
|---|---|
| Todas | 1,000 |
| Solo `tension` y `fumador` | 1,000 |
| **Sin `tension` ni `fumador`** | **0,825 ± 0,025** |
| Referencia: predecir siempre "vivo" | 0,678 |

Sin la fuga, la red detecta el 69 % de los fallecimientos y el 89 % de los supervivientes. Como en un problema médico lo más grave es no detectar un fallecimiento, el notebook analiza también el **umbral de decisión**: bajándolo de 0,5 a 0,4 se detecta el 76 % sin perder accuracy, y con 0,2 el 88 %, a cambio de más falsas alarmas.

<p align="center">
  <img src="img/fuga_de_informacion.png" width="49%">
  <img src="img/matriz_confusion_sin_fuga.png" width="40%">
</p>

**Tecnologías:** TensorFlow / Keras · pandas · scikit-learn · Matplotlib · seaborn

**Datos:** `historial_clinico.csv`, versión adaptada del *Heart Failure Clinical Records* (UCI).
