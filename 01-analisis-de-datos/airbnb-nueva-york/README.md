# Análisis exploratorio · Airbnb Nueva York

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/corderocana-dev/master-ia-big-data/blob/main/01-analisis-de-datos/airbnb-nueva-york/analisis_exploratorio_airbnb.ipynb)

Análisis exploratorio completo (AED) del dataset de alojamientos de Airbnb en Nueva York (2019), de los datos en bruto a un dataset limpio listo para modelar.

**Qué hago**
- Inspección inicial y estadística descriptiva con gráficos.
- Corrección de tipos: precios en texto a número, fechas a `datetime` y estandarización de variables con varias escrituras.
- Detección y tratamiento de valores nulos y atípicos (precios de 0 $, estancias mínimas negativas, recortes IQR).
- Estudio de correlaciones y eliminación de variables redundantes.
- Exportación del dataset limpio: **48 760 alojamientos × 18 columnas**.

<p align="center">
  <img src="img/mapa_alojamientos.png" width="45%">
  <img src="img/precios.png" width="53%">
</p>

**Tecnologías:** pandas · NumPy · Matplotlib · seaborn · statsmodels

**Datos:** `AB_NYC_2019.csv`, dataset público de Airbnb para Nueva York (2019) en el que se han introducido errores para practicar la limpieza.
