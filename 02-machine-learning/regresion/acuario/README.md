# Regresión · Peso de peces (Acuario)

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/corderocana-dev/master-ia-big-data/blob/main/02-machine-learning/regresion/acuario/regresion_acuario.ipynb)

Predicción del peso de un pez a partir de su especie y sus medidas (longitudes, altura y anchura), comparando un modelo lineal con uno polinómico.

**Qué hago**
- Análisis de las variables y de su relación con el peso.
- Regresión lineal múltiple y regresión polinómica de grado 2.
- Evaluación con partición train/test estratificada por especie y validación cruzada (k = 5).

**Resultados**

| Modelo | R² test | RMSE test | R² validación cruzada |
|---|---|---|---|
| Regresión lineal | 0,89 | 114 g | 0,87 |
| **Regresión polinómica (grado 2)** | **0,96** | **70 g** | **0,96** |

La relación entre las medidas y el peso no es lineal (el peso crece con el volumen), por eso el modelo polinómico reduce el error casi a la mitad.

**Mejora identificada:** la especie está codificada con números del 0 al 6; codificándola con *one-hot*, la regresión lineal sube de 0,87 a 0,93 de R² en validación cruzada.

<p align="center">
  <img src="img/polinomica_real_vs_predicho.png" width="38%">
  <img src="img/comparativa_modelos.png" width="60%">
</p>

**Tecnologías:** pandas · scikit-learn · Matplotlib

**Datos:** `acuario.csv` (basado en el dataset público *Fish Market*).
