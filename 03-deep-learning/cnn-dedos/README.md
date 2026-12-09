# Red convolucional · Contar dedos

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/corderocana-dev/master-ia-big-data/blob/main/03-deep-learning/cnn-dedos/cnn_dedos.ipynb)

Red neuronal convolucional (CNN) que reconoce cuántos dedos hay levantados en una imagen (de 0 a 5), con la mano derecha o con la izquierda, y que debe funcionar con **fotos hechas con el móvil**.

**Qué hago**
- Organización del dataset por clases a partir del nombre de cada imagen y carga con `image_dataset_from_directory` (80 % entrenamiento, 20 % validación).
- CNN con capas `Conv2D`, *pooling*, *Dropout* y normalización con `Rescaling`.
- Prueba con **fotos propias del móvil**: detecto por qué fallan y lo soluciono **quitando el fondo** con `rembg` (modelo de segmentación U²-Net) antes de predecir.

**Resultados**

| Prueba | Aciertos |
|---|---|
| Validación (720 imágenes del dataset) | 99,7 % |
| Fotos del móvil tal cual | 1 de 4 |
| **Fotos del móvil sin fondo** | **3 de 4** |

El 99,7 % de validación es engañoso: las imágenes de validación tienen el mismo fondo oscuro y liso que las de entrenamiento. Con una foto sobre un mantel de rayas, la red confunde las rayas con dedos y responde «5» con un 100 % de seguridad. Quitando el fondo, acierta 3 de 4 sin reentrenar. El fallo que queda (1 → 2) se debe a que mis fotos muestran el dorso de la mano y el dataset, la palma.

<p align="center">
  <img src="img/fotos_tal_cual.png" width="49%" alt="Predicciones con las fotos del móvil tal cual">
  <img src="img/fotos_sin_fondo.png" width="49%" alt="Predicciones con las fotos del móvil sin fondo">
</p>

**Tecnologías:** TensorFlow / Keras · rembg · NumPy · Pillow · scikit-learn · Matplotlib

**Datos:** 3.600 imágenes de 128×128 en escala de grises, un subconjunto del dataset público **Fingers** de Kaggle. No se incluyen en el repo: para ejecutarlo, descarga el dataset y ajusta las rutas del notebook.
