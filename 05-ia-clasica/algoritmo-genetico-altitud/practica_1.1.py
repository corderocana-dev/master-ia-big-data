import numpy as np
import pygad
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Variables globales para los mapas y resultados de fitness
mapa_completo = None
pirineos = None
all_generations_fitness = [] 

# ---------------------------------------------------------
## 1. Carga del Mapa de Altitud
# ---------------------------------------------------------
def cargar_mapa(nombre):
    """Carga los datos de altitud desde el archivo .asc."""
    global mapa_completo
    print("--- 🗺️ CARGANDO MAPA COMPLETO ---")
    try:
        with open(nombre) as f:
            ncols = int(f.readline().split()[1])
            nrows = int(f.readline().split()[1])
            f.readline(); f.readline(); f.readline()
            nodata = int(f.readline().split()[1])

            mapa = np.zeros((nrows, ncols))

            for i in range(nrows):
                fila = f.readline().strip().split()
                for j, val_str in enumerate(fila):
                    try:
                        val = float(val_str.replace(',', '.'))
                        mapa[i, j] = val if val != nodata else -2000.0
                    except ValueError:
                        mapa[i, j] = -2000.0
        
        mapa_completo = mapa
        print(f"Mapa cargado: {mapa.shape}")
        return mapa
    except Exception as e:
        print(f"ERROR al cargar el mapa: {e}")
        return None

# ---------------------------------------------------------
## 2. Recorte de la Zona de Pirineos
# ---------------------------------------------------------
def recortar_pirineos(mapa):
    """Recorta la zona de los Pirineos."""
    zona = mapa[0:1000, 4000:6000]
    print(f"Zona Pirineos recortada: {zona.shape}")
    return zona

# ---------------------------------------------------------
## 3. Función de Fitness Máximo
# ---------------------------------------------------------
def fitness_max(ga, solution, sol_idx):
    """Fitness para Estación Espacial (2000m - 3000m)."""
    x_local, y_local = int(solution[0]), int(solution[1])
    if not (0 <= x_local < pirineos.shape[0] and 0 <= y_local < pirineos.shape[1]): return -5000 
    alt = pirineos[x_local, y_local]
    if alt <= -1000.0: return -5000  
    if alt < 2000 or alt > 3000:
        if alt < 2000: return -1 * (2000 - alt)
        else: return -1 * (alt - 3000)
    return alt

# ---------------------------------------------------------
## 4. Función de Fitness Mínimo (Versión que evita 0.00m)
# ---------------------------------------------------------
def fitness_min(ga, solution, sol_idx):
    """Fitness para Embalse (0.01m - 2m). Maximiza -altitud."""
    x_local, y_local = int(solution[0]), int(solution[1])
    if not (0 <= x_local < pirineos.shape[0] and 0 <= y_local < pirineos.shape[1]): return -5000 
    alt = pirineos[x_local, y_local]
    if alt <= -1000.0: return -5000 

    # Rango deseado: 0.01m a 2m
    if alt < 0.01 or alt > 2: # Cambiado de 0 a 0.01
        if alt < 0.01: 
            # Penaliza si es muy bajo o cero, empujando la búsqueda hacia el límite de 0.01m
            return -1000 + alt 
        else: 
            # Penalización fuerte por ser muy alto
            return -(alt * 10)
    
    # CASO ÓPTIMO (0.01m <= alt <= 2m):
    return -alt # Esto hará que el GA busque el valor más cercano a 0.01m.

# ---------------------------------------------------------
## 5. Ejecutar Algoritmo Genético
# ---------------------------------------------------------
def ejecutar_ga(fitness_function, titulo="Resultado"):
    global pirineos, all_generations_fitness
    
    x_max = pirineos.shape[0] - 1
    y_max = pirineos.shape[1] - 1
    gene_space = [{'low': 0, 'high': x_max, 'step': 1}, {'low': 0, 'high': y_max, 'step': 1}]

    ga = pygad.GA(
        num_generations=150,
        sol_per_pop=500,
        num_parents_mating=50,
        fitness_func=fitness_function,
        num_genes=2,
        gene_space=gene_space,
        gene_type=int,
        mutation_type="random",         
        mutation_num_genes=1,           
        crossover_type="two_points",
        on_generation=lambda ga_instance: all_generations_fitness.append((titulo, ga_instance.best_solution()[1]))
    )

    ga.run()

    sol, fit, idx = ga.best_solution()
    x_local, y_local = int(sol[0]), int(sol[1]) 
    alt = pirineos[x_local, y_local]

    print(f"\n===== RESULTADO OBTENIDO: {titulo} =====")
    print(f"Coordenadas locales zona Pirineos (fila, columna): ({x_local}, {y_local})")
    print(f"Altitud encontrada: {alt:.2f} m")

    columna_x_real = y_local + 4000 
    fila_y_real = x_local
    print(f"Coordenadas REALES en mapa original (x, y): ({columna_x_real}, {fila_y_real})")

    return (x_local, y_local, alt) 

# ---------------------------------------------------------
## 7. Visualización 3D ÚNICA (CORREGIDA para Etiquetas de Coordenada X)
# ---------------------------------------------------------
def visualizar_3d_puntos_y_fitness(res_max, res_min):
    """Genera el gráfico 3D del relieve (incluyendo negativos) y un gráfico 2D de fitness."""
    print("\n--- 🏔️ GENERANDO VISUALIZACIÓN 3D ÚNICA Y FITNESS ---")
    
    # Extraer coordenadas locales
    x_max_local, y_max_local, alt_max = res_max
    x_min_local, y_min_local, alt_min = res_min

    # --- Configuración de la Figura ---
    fig = plt.figure(figsize=(18, 8))

    # --- 1. Subplot 3D: Relieve de los Pirineos ---
    ax1 = fig.add_subplot(121, projection='3d') # 1 fila, 2 columnas, posición 1
    ax1.set_title("Relieve 3D de Pirineos (Altitud -2000m a 3000m)", fontsize=14)
    
    Y_mesh, X_mesh = np.meshgrid(np.arange(pirineos.shape[1]), np.arange(pirineos.shape[0]))
    Z_alt = pirineos # Incluye valores negativos
    
    surf = ax1.plot_surface(X_mesh, Y_mesh, Z_alt, 
                           cmap='viridis', linewidth=0, antialiased=False, alpha=0.8)

    # **AJUSTE DEL EJE Z (Altitud)**
    ax1.set_zlim(-2000, 3000) 
    
    # **AJUSTE DE LAS ETIQUETAS DEL EJE X (Columnas 4000-6000):**
    
    # El eje Y del gráfico 3D representa las Columnas (X real)
    y_ticks_local = np.linspace(0, pirineos.shape[1] - 1, 5, dtype=int) 
    y_labels_real = np.linspace(4000, 6000, 5, dtype=int)
    
    ax1.set_yticks(y_ticks_local)
    ax1.set_yticklabels(y_labels_real)
    
    # El eje X del gráfico 3D representa las Filas (Y real 0-1000)
    x_ticks_local = np.linspace(0, pirineos.shape[0] - 1, 5, dtype=int) 
    ax1.set_xticks(x_ticks_local)
    
    # Marcar el Máximo (Rojo, triángulo)
    ax1.scatter(x_max_local, y_max_local, alt_max, 
               color='red', marker='^', s=250, label=f'Máximo ({alt_max:.2f}m)', depthshade=False)
    
    # Marcar el Mínimo (Azul, triángulo invertido)
    ax1.scatter(x_min_local, y_min_local, alt_min, 
               color='blue', marker='v', s=250, label=f'Mínimo ({alt_min:.2f}m)', depthshade=False)

    # Ejes y Leyenda
    ax1.set_xlabel('Filas Y (0-1000)', labelpad=10)
    ax1.set_ylabel('Columnas X (4000-6000)', labelpad=10)
    ax1.set_zlabel('Altitud (m)', labelpad=10)
    ax1.legend()
    fig.colorbar(surf, ax=ax1, shrink=0.6, aspect=10, label='Altitud (m)')
    
    # --- 2. Subplot 2D: Fitness del GA ---
    ax2 = fig.add_subplot(122) 
    ax2.set_title("Evolución del Fitness (Máximo y Mínimo)", fontsize=14)
    ax2.set_xlabel("Generación")
    ax2.set_ylabel("Mejor Fitness")

    max_fitness = [f[1] for f in all_generations_fitness if f[0] == "Estación Espacial (> 2000m)"]
    min_fitness = [f[1] for f in all_generations_fitness if f[0] == "Embalse (1m - 2m)"]
    
    ax2.plot(max_fitness, label='Máximo (Fitness de altitud)', color='red')
    ax2.plot(min_fitness, label='Mínimo (Fitness de -altitud)', color='blue')

    ax2.legend()
    
    plt.tight_layout()
    plt.show()

# ---------------------------------------------------------
## 6. Programa Principal
# ---------------------------------------------------------
if __name__ == "__main__":
    
    mapa = cargar_mapa("altitud.asc")
    
    if mapa is not None:
        pirineos = recortar_pirineos(mapa)

        # A) Búsqueda del Máximo
        print("\n--- INICIANDO BÚSQUEDA A) MÁXIMA ALTITUD ---")
        res_max = ejecutar_ga(fitness_max, "Estación Espacial (> 2000m)")
        
        # B) Búsqueda del Mínimo
        print("\n--- INICIANDO BÚSQUEDA B) MÍNIMA ALTITUD ---")
        res_min = ejecutar_ga(fitness_min, "Embalse (1m - 2m)")
        
        # C) Visualización final
        visualizar_3d_puntos_y_fitness(res_max, res_min)