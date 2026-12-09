import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# 1. Definición de universos de discurso (rangos)
# Temperatura: -10 a 40 grados
temperatura = ctrl.Antecedent(np.arange(-10, 41, 1), 'temperatura')
# Humedad: 0 a 100 por ciento
humedad = ctrl.Antecedent(np.arange(0, 101, 1), 'humedad')
# Potencia: 0 a 100 por ciento
potencia = ctrl.Consequent(np.arange(0, 101, 1), 'potencia')

# 2. Funciones de pertenencia (automáticas para que estén espaciadas)
temperatura.automf(3, names=['baja', 'media', 'alta'])
humedad.automf(3, names=['baja', 'media', 'alta'])

# Potencia: muy baja, baja, alta y muy alta
potencia['muy_baja'] = fuzz.trimf(potencia.universe, [0, 0, 33])
potencia['baja'] = fuzz.trimf(potencia.universe, [0, 33, 66])
potencia['alta'] = fuzz.trimf(potencia.universe, [33, 66, 100])
potencia['muy_alta'] = fuzz.trimf(potencia.universe, [66, 100, 100])

# 3. Definición de Reglas 
regla1 = ctrl.Rule(temperatura['alta'] & (humedad['alta'] | humedad['media']), potencia['muy_baja'])
regla2 = ctrl.Rule(temperatura['media'], potencia['baja'])
regla3 = ctrl.Rule(temperatura['baja'], potencia['alta'])
regla4 = ctrl.Rule(temperatura['baja'] & humedad['alta'], potencia['muy_alta'])

# 4. Sistema de control
sistema_control = ctrl.ControlSystem([regla1, regla2, regla3, regla4])
calefaccion = ctrl.ControlSystemSimulation(sistema_control)

# --- EJECUCIÓN DE CASOS ---
def calcular_calefaccion(t, h):
    calefaccion.input['temperatura'] = t
    calefaccion.input['humedad'] = h
    calefaccion.compute()
    print(f"Para T={t}°C y H={h}% -> Potencia: {calefaccion.output['potencia']:.2f}%")

print("--- RESULTADOS DE LA PRÁCTICA 1.3 ---")
calcular_calefaccion(35, 80)  # Caso 1: Calor y mucha humedad
calcular_calefaccion(15, 50)  # Caso 2: Temperatura media
calcular_calefaccion(-5, 90)  # Caso 3: Mucho frío y humedad alta