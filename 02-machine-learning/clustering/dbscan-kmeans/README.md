# Clustering · DBSCAN, KMeans y KMeans con kernel

Dos prácticas sobre datasets sintéticos con formas que KMeans clásico no puede separar.

**DBSCAN con tres círculos concéntricos** [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/corderocana-dev/master-ia-big-data/blob/main/02-machine-learning/clustering/dbscan-kmeans/dbscan_circulos.ipynb)

<p align="center">
  <img src="img/circulos_distancias.png" width="49%" alt="Histograma de distancias al origen con tres picos">
  <img src="img/circulos_dbscan.png" width="49%" alt="Agrupación final de DBSCAN">
</p>

**DBSCAN, KMeans y KMeans con kernel** [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/corderocana-dev/master-ia-big-data/blob/main/02-machine-learning/clustering/dbscan-kmeans/dbscan_kmeans_rkhs.ipynb)

<p align="center">
  <img src="img/comparativa_tres_algoritmos.png" width="100%" alt="Comparativa de DBSCAN, KMeans y KMeans-RKHS">
</p>
<p align="center">
  <img src="img/kmeans_rkhs_gamma.png" width="70%" alt="KMeans-RKHS con 16 valores de gamma">
</p>

| Notebook | Contenido |
|---|---|
| `dbscan_circulos.ipynb` | Escalado, PCA y búsqueda de los hiperparámetros de **DBSCAN** para separar tres círculos concéntricos de distinta densidad. |
| `dbscan_kmeans_rkhs.ipynb` | Comparativa de **DBSCAN**, **KMeans** y **KMeans con kernel RBF (RKHS)** sobre cuatro formas geométricas, con validación interna (silueta, Calinski-Harabasz) y externa (ARI, NMI…). |

**Resultados de la práctica de círculos:** con eps = 0,49 y min_samples = 4, DBSCAN separa el disco central y los dos anillos (1.000, 750 y 300 puntos) sin ningún punto de ruido. El Silhouette es bajo (0,21) aunque la agrupación es correcta, porque este índice penaliza los grupos no convexos como los anillos.

**Resultados de la comparativa:** DBSCAN (eps = 1,7) y KMeans con kernel RBF (gamma = 0,03) llegan exactamente a la misma agrupación (ARI = 1) y separan las cuatro figuras. KMeans clásico acierta con las dos nubes, pero corta los anillos en diagonal con fronteras rectas (ARI = 0,67). DBSCAN es además el más estable: da el mismo resultado con cualquier eps entre 1,7 y 3,3.

En las dos prácticas se ve la misma lección: **Silhouette y Calinski-Harabasz premian agrupaciones incorrectas** cuando las formas no son convexas, así que no sirven como único criterio de elección.

**Tecnologías:** pandas · NumPy · scikit-learn · SciPy · Matplotlib

**Datos:** los notebooks descargan los datasets sintéticos de la práctica con `gdown`.
