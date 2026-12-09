# Preparación de datos · Titanic

Preparación del dataset del Titanic para usarlo después en un modelo de clasificación.

<p align="center">
  <img src="img/supervivencia_por_sexo.png" width="49%" alt="Supervivencia por sexo">
  <img src="img/supervivencia_por_clase.png" width="49%" alt="Supervivencia por clase">
</p>

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/corderocana-dev/master-ia-big-data/blob/main/02-machine-learning/clasificacion/titanic/titanic.ipynb)

**Qué hago**
- Codificación de variables de texto (sexo, puerto de embarque) a números.
- Limpieza de nulos y de valores fuera de rango.
- Análisis estadístico de la supervivencia según sexo y clase.
- Escalado de todos los atributos con `MinMaxScaler` y exportación del CSV resultante.

**Tecnologías:** pandas · NumPy · scikit-learn · Matplotlib · seaborn

**Datos:** `titanic.csv` (dataset público del Titanic, ya preparado).
