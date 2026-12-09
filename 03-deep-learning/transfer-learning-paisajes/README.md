# Transfer learning · Clasificar paisajes (playa o montaña)

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/corderocana-dev/master-ia-big-data/blob/main/03-deep-learning/transfer-learning-paisajes/transfer_learning_paisajes.ipynb)

Clasificador de fotos de playa y montaña para una agencia de viajes, con solo 100 imágenes por clase. El objetivo era superar el 60 % de acierto.

**Qué hago**
- **Transfer learning en dos fases** con **VGG16** preentrenada en ImageNet:
  1. *Feature extraction*: VGG16 congelada y un clasificador pequeño encima (`GlobalAveragePooling` + `Dropout` + 1 neurona).
  2. *Fine tuning*: descongelo el último bloque convolucional y lo ajusto con un *learning rate* muy bajo (1e-5).
- Preprocesado propio de VGG16 y *data augmentation* (volteos, rotaciones y zoom aleatorios).
- Evaluación con informe de métricas y matriz de confusión.

**Resultado:** **97,5 % de acierto en validación** (39 de 40 fotos): todas las montañas bien y una sola playa confundida.

**Un fallo de evaluación detectado y corregido.** La primera versión daba un 45 %. No era culpa del modelo: entrenamiento y validación se cargaban con dos llamadas distintas (una con `shuffle=True` y otra con `shuffle=False`), así que Keras las repartía de forma diferente. La validación acababa formada **solo por fotos de playa, y 30 de las 40 también estaban en entrenamiento**. Además, el `cache()` iba después de la aumentación y la anulaba. Ahora el reparto se hace en una sola llamada y el notebook comprueba que las clases están equilibradas y que no hay imágenes compartidas.

<p align="center">
  <img src="img/curvas_entrenamiento.png" width="68%" alt="Curvas de pérdida y precisión en las dos fases de entrenamiento">
  <img src="img/matriz_confusion.png" width="30%" alt="Matriz de confusión en validación">
</p>

**Tecnologías:** TensorFlow / Keras · NumPy · scikit-learn · Matplotlib

**Datos:** 200 fotos (100 de playa y 100 de montaña) proporcionadas en el curso. No se incluyen en el repo; los resultados se ven en el propio notebook.
