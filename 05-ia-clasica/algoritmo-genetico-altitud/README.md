# Algoritmo genético · Buscar el punto más alto de un mapa

Uso de un **algoritmo genético** para encontrar el punto de máxima altitud en un mapa digital de elevaciones, sin recorrerlo entero.

**Qué hago**
- Carga de un modelo digital del terreno (formato `.asc`) y representación en 3D.
- Algoritmo genético con **PyGAD**: cada individuo es una coordenada y la función de *fitness* es su altitud.
- Seguimiento de la evolución del *fitness* generación a generación.
- En `memoria.pdf` se explican el planteamiento y los resultados.

**Tecnologías:** Python · PyGAD · NumPy · Matplotlib

**Datos:** el mapa de altitudes (`altitud.asc`, unos 550 MB) no se incluye porque supera el límite de tamaño de GitHub.
