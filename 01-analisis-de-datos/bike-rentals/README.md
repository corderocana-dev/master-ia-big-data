# Ingeniería de propiedades · Bike Rentals

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/corderocana-dev/master-ia-big-data/blob/main/01-analisis-de-datos/bike-rentals/ingenieria_propiedades_bike.ipynb)

Predicción del número de bicicletas alquiladas al día en Washington D. C. (2011-2012), aplicando a cada variable la transformación adecuada antes de entrenar el modelo.

**Qué hago**
- Clasificación de las variables (numéricas, categóricas, binarias y cíclicas) y tratamiento específico de cada tipo.
- Recorte de atípicos con IQR, escalado *MinMax* de las numéricas y codificación *one-hot* de las categóricas (estación, día de la semana, tiempo y mes).
- Regresión lineal evaluada con validación cruzada K-Fold (5 particiones).

**Resultado:** R² medio de **0,83** y RMSE medio de unas **800 bicicletas/día** (sobre una media de 4.504) en validación cruzada. Las variables con más peso son la temperatura y el año.

<p align="center">
  <img src="img/impacto_categoricas.png" width="58%">
  <img src="img/prediccion_vs_real.png" width="38%">
</p>

**Tecnologías:** pandas · scikit-learn · Matplotlib · seaborn

**Datos:** `bike_rentals.csv` (Bike Sharing Dataset, UCI).
