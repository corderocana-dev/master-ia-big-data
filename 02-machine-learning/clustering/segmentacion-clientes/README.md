# Clustering · Segmentación de clientes

Segmentación de los clientes de un centro comercial según edad, ingresos y puntuación de gasto, comparando un agrupamiento "duro" con uno difuso.

<p align="center">
  <img src="img/kmeans_ingresos_gasto.png" width="49%" alt="Grupos de KMeans en ingresos frente a gasto">
  <img src="img/fuzzy_ingresos_gasto.png" width="49%" alt="Grupos de Fuzzy C-means en ingresos frente a gasto">
</p>

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/corderocana-dev/master-ia-big-data/blob/main/02-machine-learning/clustering/segmentacion-clientes/fuzzy_cmeans_clientes.ipynb)

**Qué hago**
- **KMeans** con selección del número de grupos mediante el criterio BIC.
- **Fuzzy C-means** con el índice de Xie-Beni: cada cliente tiene un grado de pertenencia a cada grupo, lo que permite detectar clientes "frontera".
- Interpretación de los centroides de cada segmento y exportación de los clientes agrupados.

**Resultados**
- **KMeans (K = 4):** agrupa sobre todo por género y edad (jóvenes con gasto alto y mayores con gasto bajo), con ingresos casi iguales en los cuatro grupos.
- **Fuzzy C-means (K = 8):** sí separa los segmentos de interés comercial: altos ingresos y alto gasto (82 k$, 79), altos ingresos y bajo gasto (83 k$, 16) y bajos ingresos y alto gasto (29 k$, 75).

**Tecnologías:** pandas · scikit-learn · scikit-fuzzy · Matplotlib · seaborn

**Datos:** `Mall_Customers.csv` (dataset público *Mall Customer Segmentation*).
