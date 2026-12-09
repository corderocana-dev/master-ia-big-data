# Máster en Inteligencia Artificial y Big Data

Prácticas del **Curso de Especialización (Máster FP) en Inteligencia Artificial y Big Data** (I.E.S. Camas, 2025-2026), organizadas por área técnica: del análisis de datos al deep learning, PLN, IA clásica y Big Data.

Cada carpeta tiene su propio README con el problema, el enfoque y los resultados. Los notebooks se guardan **ejecutados**, así que en GitHub se ven las salidas y las gráficas sin tener que ejecutar nada.

## Un vistazo

<table>
  <tr>
    <td width="33%" align="center"><a href="01-analisis-de-datos/airbnb-nueva-york"><img src="01-analisis-de-datos/airbnb-nueva-york/img/mapa_alojamientos.png" alt="Mapa de alojamientos de Airbnb en Nueva York"></a><br><sub><b>Airbnb NY</b> · análisis exploratorio</sub></td>
    <td width="33%" align="center"><a href="02-machine-learning/clustering/dbscan-kmeans"><img src="02-machine-learning/clustering/dbscan-kmeans/img/comparativa_tres_algoritmos.png" alt="DBSCAN, KMeans y KMeans con kernel sobre formas no convexas"></a><br><sub><b>DBSCAN vs KMeans</b> · clustering</sub></td>
    <td width="33%" align="center"><a href="03-deep-learning/red-neuronal-clinica"><img src="03-deep-learning/red-neuronal-clinica/img/fuga_de_informacion.png" alt="Efecto de la fuga de información en la red neuronal"></a><br><sub><b>Red neuronal clínica</b> · fuga de información</sub></td>
  </tr>
  <tr>
    <td align="center"><a href="03-deep-learning/transfer-learning-paisajes"><img src="03-deep-learning/transfer-learning-paisajes/img/curvas_entrenamiento.png" alt="Curvas de entrenamiento del transfer learning con VGG16"></a><br><sub><b>Transfer learning</b> · VGG16, 97,5 %</sub></td>
    <td align="center"><a href="03-deep-learning/cnn-dedos"><img src="03-deep-learning/cnn-dedos/img/fotos_sin_fondo.png" alt="Predicciones de la CNN con fotos propias sin fondo"></a><br><sub><b>CNN contar dedos</b> · fotos del móvil</sub></td>
    <td align="center"><a href="05-ia-clasica/piedra-papel-tijera"><img src="05-ia-clasica/piedra-papel-tijera/img/partidas_ganadas.png" alt="Partidas ganadas por cada estrategia contra ppt"></a><br><sub><b>Piedra, papel o tijera</b> · estrategia bayesiana</sub></td>
  </tr>
</table>

## Prácticas

### 01 · Análisis de datos
| Práctica | Técnicas | Resultado |
|---|---|---|
| [Airbnb Nueva York](01-analisis-de-datos/airbnb-nueva-york) | Análisis exploratorio, limpieza, nulos, atípicos y correlaciones | Dataset limpio listo para modelar |
| [Bike Rentals](01-analisis-de-datos/bike-rentals) | Ingeniería de propiedades, *one-hot*, escalado, K-Fold | R² = 0,83 |

### 02 · Machine learning
| Práctica | Técnicas | Resultado |
|---|---|---|
| [Acuario](02-machine-learning/regresion/acuario) | Regresión lineal y polinómica | R² = 0,96 en test |
| [Insuficiencia cardiaca](02-machine-learning/clasificacion/insuficiencia-cardiaca) | Regresión logística, LDA, QDA, SVC, árboles, Grid Search y detección de fuga de información | Accuracy = 0,78 sin las variables con fuga (0,98 con ellas) |
| [Cáncer de mama](02-machine-learning/clasificacion/cancer-de-mama) | Naive Bayes y kNN | Accuracy = 0,96 en test |
| [Titanic](02-machine-learning/clasificacion/titanic) | Preparación de datos y `MinMaxScaler` | Dataset preparado |
| [Segmentación de clientes](02-machine-learning/clustering/segmentacion-clientes) | KMeans (BIC) y Fuzzy C-means (Xie-Beni) | Segmentos de clientes |
| [DBSCAN y KMeans](02-machine-learning/clustering/dbscan-kmeans) | DBSCAN, KMeans, KMeans con kernel RBF y PCA | Separación de formas no convexas |

### 03 · Deep learning
| Práctica | Técnicas |
|---|---|
| [Red neuronal clínica](03-deep-learning/red-neuronal-clinica) | Red densa con Keras, Dropout, EarlyStopping, K-Fold sin fugas y detección de fuga de información (accuracy real 0,83) |
| [CNN contar dedos](03-deep-learning/cnn-dedos) | CNN de 6 clases, cambio de dominio con fotos del móvil y quitado de fondo con `rembg` (de 1 a 3 aciertos de 4) |
| [Transfer learning paisajes](03-deep-learning/transfer-learning-paisajes) | VGG16 en dos fases (*feature extraction* + *fine tuning*), *data augmentation* y corrección de una validación mal construida (accuracy 0,975) |

### 04 · Procesamiento del lenguaje
| Práctica | Técnicas |
|---|---|
| [Análisis de texto](04-procesamiento-lenguaje/analisis-texto-nltk) | NLTK: tokenización y etiquetado gramatical |
| [Buscador de documentos](04-procesamiento-lenguaje/buscador-documentos) | Índice invertido con Whoosh sobre PDF |

### 05 · IA clásica
| Práctica | Técnicas | Resultado |
|---|---|---|
| [Piedra, papel o tijera](05-ia-clasica/piedra-papel-tijera) | Detección de sobreajuste, análisis de cómo se generan los datos y estrategia bayesiana de recuento | Gana el 72 % de las partidas no vistas |
| [Algoritmo genético](05-ia-clasica/algoritmo-genetico-altitud) | PyGAD: búsqueda del punto más alto de un mapa | |
| [Planificación PDDL](05-ia-clasica/planificacion-pddl) | Planificación automática de rutas para un robot | |
| [Lógica difusa](05-ia-clasica/logica-difusa) | Control difuso de un climatizador con scikit-fuzzy | |

### 06 · Big Data
| Práctica | Técnicas |
|---|---|
| [JSON, XML y APIs](06-big-data/json-xml) | APIs REST, ElementTree, lxml y XPath |
| [MongoDB](06-big-data/mongodb) | PyMongo y *aggregation pipeline* |
| [Neo4j](06-big-data/neo4j) | Cypher, Dijkstra y coeficiente de clustering |

Además: Spark, Hadoop MapReduce, Apache Flume y QlikSense, que se explican en el [README de Big Data](06-big-data).

## Tecnologías

**Lenguaje:** Python  
**Datos:** pandas · NumPy · Matplotlib · seaborn · statsmodels  
**Machine learning:** scikit-learn · scikit-fuzzy · PyGAD  
**Deep learning:** TensorFlow · Keras · rembg  
**PLN:** NLTK · Whoosh  
**Big Data:** MongoDB · Neo4j · Apache Spark · Hadoop · Apache Flume · QlikSense  
**Entorno:** Jupyter · Google Colab

## Cómo ejecutarlo

Los notebooks están pensados para **Google Colab**: ábrelos desde GitHub con *Archivo → Abrir cuaderno → GitHub*. Para ejecutarlos en local:

```bash
pip install -r requirements.txt
jupyter notebook
```

Algunos datasets no se incluyen por tamaño o porque no son míos; cada README indica de dónde salen.

## Asignaturas de origen

| Asignatura | Prácticas |
|---|---|
| Programación de Inteligencia Artificial | Airbnb, Bike Rentals, Acuario, Insuficiencia cardiaca, Red neuronal, CNN dedos, Transfer learning, Piedra, papel o tijera |
| Sistemas de Aprendizaje Automático | Titanic, Cáncer de mama, Segmentación de clientes, DBSCAN y KMeans |
| Modelos de Inteligencia Artificial | Algoritmo genético, PDDL, Lógica difusa, Análisis de texto, Buscador de documentos |
| Big Data Aplicado · Sistemas de Big Data | JSON/XML, MongoDB, Neo4j, Spark, Hadoop, Flume y QlikSense |

---

**Antonio Cordero Caña** · [Portfolio](https://corderocana-dev.github.io/) · [LinkedIn](https://www.linkedin.com/in/antonio-cordero-cana/)
