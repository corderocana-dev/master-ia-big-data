# Importar la librería JSON
import json
# Leer la configuración de conexión desde variables de entorno
import os
# Importar datetime
from datetime import datetime, timezone
# Importamos la clase para conectarnos a la base de datos
from MongoDBConector import MongoDBConector

def mostrarMenu():
    print("\nMENÚ DE OPCIONES")
    print("0 - Salir")
    print("1 - Abrir conexión")
    print("2 - Cargar JSON de documentos en MongoDB")
    print("3 - Mostrar los restaurantes dado un código postal")
    print("4 - Mostrar los restaurantes cuyo nombre o distrito empiecen por la cadena introducida")
    print("5 - Mostrar el número de restaurante que hay por tipo de cocina (ordenador de mayor a menor número)")
    print("6 - Mostrar los cinco restaurantes con mejor calificación promedio")
    print("7 - Introducir una nueva inspección a un restaurante")
    print("8 - Consulta definida por usuario (Indicar lo que se va a hacer)")
    print("9 - Borrar todos los dodumentos")
    print("10 - Cerrar conexión")


# Función del programa principal
def main():
    continuar = True
    conexion = None
    nombreColeccion = "restaurantes"
    
    while continuar:
        mostrarMenu()
        opcion = input("Seleccione una opción: ")
        match opcion:
            case "0":
                # Finalizar el programa sin usar el break
                print("\n11 - Terminando el programa...")
                # Por seguridad, si el usuario se olvida de cerrar conexión, la cerramos nosotros
                if conexion is not None:
                    conexion.cerrarConexion()
                
                print("¡Gracias por usar el sistema de gestión! Adiós.")
                continuar = False # Esto rompe el bucle while y cierra la aplicación

            case "1":
                # Crear la conexión a la BBDD y guardar en variable
                # Los datos de conexión se leen de variables de entorno (ver README)
                conexion = MongoDBConector(
                    host = os.getenv("MONGO_HOST", "localhost"),
                    puerto = int(os.getenv("MONGO_PORT", "27017")),
                    usuario= os.getenv("MONGO_USER", ""),
                    password= os.getenv("MONGO_PASSWORD", ""),
                    bbddAuth= os.getenv("MONGO_AUTH_DB", "admin"),
                    bbdd= os.getenv("MONGO_DB", "restaurantes")
                )
                conexion.conectar()

            case "2":
                # Cargar el fichero JSON y realizar el insert a la base de datos siempre que se haya establecido la conexión con la base de datos
                print("2 - Cargando JSON...")
                # 1. Comprobar que la conexión está abierta
                if conexion is not None and conexion.db is not None:
                    
                    # 2. Comprobar si ya existen documentos para no duplicar
                    num_existentes = conexion.contarDocumentosColeccion(nombreColeccion)
                    
                    if num_existentes > 0:
                        print(f"La colección ya contiene {num_existentes} documentos. No se insertarán duplicados.")
                    else:
                        try:
                            # 3. Leer el archivo JSON
                            with open("restaurantes.json", "r", encoding="utf-8") as f:
                                datos_json = json.load(f)
                            
                            # 4. Insertar y obtener IDs
                            lista_ids = conexion.insertarDocumentosColeccion(nombreColeccion, datos_json)
                            
                            # 5. Mostrar IDs y número de insertados
                            print("IDs insertados:")
                            for id_doc in lista_ids:
                                print(id_doc)
                            
                            print(f"\nTOTAL: Se han insertado {len(lista_ids)} documentos correctamente.")
                            
                        except FileNotFoundError:
                            print("Error: El archivo 'restaurantes.json' no existe en la carpeta.")
                        except Exception as e:
                            print(f"Error al procesar el archivo: {e}")
                else:
                    print("Error: Primero debes abrir la conexión (Opción 1).")

            case "3":
                # Mostrar los nombre de los restaurantes del código postal introducido siempre que se haya establecido la conexión con la base de datos
                print("\n3 - Mostrar los restaurantes dado un código postal")
                if conexion is not None and conexion.db is not None:
                    
                    cp_valido = False
                    # Bucle que se repite hasta que el CP sea correcto
                    while not cp_valido:
                        cp_usuario = input("Introduce el código postal (debe tener 5 dígitos): ")
                        
                        # Comprobamos que tenga 5 dígitos y sean números
                        if len(cp_usuario) == 5 and cp_usuario.isdigit():
                            cp_valido = True # Esto rompe el bucle while
                            
                            filtro = {"direccion.codigo_postal": cp_usuario}
                            resultados = conexion.consultarDocumentos(nombreColeccion, filtro)
                            
                            if resultados:
                                lista_resultados = list(resultados)
                                if len(lista_resultados) > 0:
                                    print(f"\nSe han encontrado {len(lista_resultados)} restaurantes en el CP {cp_usuario}:")
                                    for rest in lista_resultados:
                                        print(f"- {rest.get('nombre', 'Sin nombre')}")
                                else:
                                    print(f"No se han encontrado restaurantes con el CP {cp_usuario}.\n")
                        else:
                            print("ERROR: El código postal no es válido. Debe tener exactamente 5 números.\n")
                            # No cambiamos cp_valido, así que volverá a pedirlo
                else:
                    print("Error: Primero debes abrir la conexión (Opción 1).\n")

            case "4":
                # Mostrar los restaurantes cuyo nombre o distrito empiecen por la cadena introducida siempre que se haya establecido la conexión con la base de datos
                print("\n4 - Buscar por nombre o distrito (que empiece por...)")
                if conexion is not None and conexion.db is not None:
                    
                    texto_valido = False
                    while not texto_valido:
                        busqueda = input("Introduce el texto a buscar (mínimo 1 carácter): ").strip()
                        
                        # Validación: longitud mínima de 1
                        if len(busqueda) >= 1:
                            texto_valido = True
                            
                            # Filtro con OR ($or) para buscar en 'nombre' O en 'distrito'
                            # Usamos ^ para indicar que "empiece por" y $options: i para ignorar mayúsculas
                            filtro = {
                                "$or": [
                                    {"nombre": {"$regex": f"^{busqueda}", "$options": "i"}},
                                    {"distrito": {"$regex": f"^{busqueda}", "$options": "i"}}
                                ]
                            }
                            
                            resultados = conexion.consultarDocumentos(nombreColeccion, filtro)
                            
                            if resultados:
                                # Convertimos a lista para contar y mostrar
                                lista_resultados = list(resultados)
                                num_encontrados = len(lista_resultados)
                                
                                print(f"\nSe han encontrado {num_encontrados} documentos:")
                                
                                for rest in lista_resultados:
                                    # El enunciado pide mostrar el OBJETO COMPLETO
                                    print(rest)
                                
                                print(f"\nTotal de restaurantes encontrados: {num_encontrados}")
                        else:
                            print("ERROR: Debes introducir al menos un carácter.")
                else:
                    print("Error: Primero debes abrir la conexión (Opción 1).\n")

            case "5":
                # Mostrar el número de restaurante que hay por tipo de cocina siempre que se haya establecido la conexión con la base de datos
                print("\n5 - Número de restaurantes por tipo de cocina (Ordenados de mayor a menor)")
                if conexion is not None and conexion.db is not None:
                    
                    # Definimos el pipeline de agregación
                    pipeline = [
                        # 1. Agrupamos por tipo_cocina y contamos
                        {
                            "$group": {
                                "_id": "$tipo_cocina", 
                                "total": {"$sum": 1}
                            }
                        },
                        # 2. Ordenamos por el campo 'total' de mayor a menor (-1)
                        {
                            "$sort": {"total": -1}
                        }
                    ]
                    
                    resultados = conexion.obtenerAgregacion(nombreColeccion, pipeline)
                    
                    if resultados:
                        print(f"{'TIPO DE COCINA':<40} | {'CANTIDAD'}")
                        print("-" * 55)
                        for item in resultados:
                            # _id contiene el nombre de la cocina porque agrupamos por ese campo
                            cocina = item.get("_id", "Desconocido")
                            total = item.get("total", 0)
                            print(f"{str(cocina):<40} | {total}")
                    else:
                        print("No se han encontrado datos para mostrar.")
                else:
                    print("Error: Primero debes abrir la conexión (Opción 1).")

            case "6":
                # Mostrar los cinco restaurantes con mejor calificación promedio siempre que se haya establecido la conexión con la base de datos
                print("\n6 - Los 5 restaurantes con mejor calificación promedio")
                if conexion is not None and conexion.db is not None:
                    
                    pipeline = [
                        # 1. Calculamos el promedio de las puntuaciones en el campo 'inspecciones'
                        {
                            "$project": {
                                "nombre": 1,
                                "promedio": {"$avg": "$inspecciones.puntuacion"}
                            }
                        },
                        # 2. Ordenamos por el promedio de mayor a menor (-1)
                        {
                            "$sort": {"promedio": -1}
                        },
                        # 3. Nos quedamos solo con los 5 primeros
                        {
                            "$limit": 5
                        }
                    ]
                    
                    resultados = conexion.obtenerAgregacion(nombreColeccion, pipeline)
                    
                    if resultados:
                        print(f"{'RESTAURANTE':<40} | {'PUNTUACIÓN PROMEDIO'}")
                        print("-" * 65)
                        for res in resultados:
                            nombre = res.get("nombre", "Sin nombre")
                            promedio = res.get("promedio", 0)
                            # Mostramos el promedio con 2 decimales para que quede limpio
                            print(f"{nombre:<40} | {promedio:.2f}")
                        print("\n")
                    else:
                        print("No se pudieron calcular los promedios.")
                else:
                    print("Error: Primero debes abrir la conexión (Opción 1).")

            case "7":
                # Insertar una nota a un restaurante siempre que se haya establecido la conexión con la base de datos.
                # Hay insertar el ID del restaurante y comprobar que exista el mismo
                # Fecha en formato Unix timestamp (milisegundos) int(datetime.now(timezone.utc).timestamp() * 1000)  
                print("\n7 - Introducir una nueva inspección")
                if conexion is not None and conexion.db is not None:
                    # 1. Pedir ID y comprobar si existe
                    id_rest = input("Introduce el restaurante_id (ej. 30075445): ")
                    restaurante = conexion.encontrarDocumento(nombreColeccion, {"restaurante_id": id_rest})
                    
                    if restaurante:
                        print(f"Restaurante encontrado: {restaurante['nombre']}")
                        
                        # 2. Validar Calificación (A, B, C, P, Z)
                        calif = ""
                        while calif not in ["A", "B", "C", "P", "Z"]:
                            calif = input("Introduce calificación (A, B, C, P o Z): ").upper()
                        
                        # 3. Validar Puntuación (0 - 50)
                        puntos = -1
                        while puntos < 0 or puntos > 50:
                            try:
                                puntos = int(input("Introduce puntuación (0 a 50): "))
                            except ValueError:
                                print("Por favor, introduce un número entero.")

                        # 4. Crear el objeto de la nueva inspección con fecha actual
                        nueva_inspeccion = {
                            "fecha": {"$date": int(datetime.now(timezone.utc).timestamp() * 1000)},
                            "calificacion": calif,
                            "puntuacion": puntos
                        }

                        # 5. Guardar en la base de datos
                        if conexion.insertarEnLista(nombreColeccion, {"restaurante_id": id_rest}, "inspecciones", nueva_inspeccion):
                            print("¡Inspección añadida correctamente!")
                        else:
                            print("No se pudo añadir la inspección.")
                    else:
                        print(f"Error: No existe ningún restaurante con el ID {id_rest}")
                else:
                    print("Error: Conecta primero (Opción 1).")

            case "8":
                # Consulta voluntaria definida por el alumno siempre que se haya establecido la conexión con la base de datos.
                print("\n8 - Buscar el restaurante con la puntuación más alta (peor nota)")
                if conexion is not None and conexion.db is not None:
                    # Pedimos las dos condiciones por teclado (validando que no estén vacías)
                    distrito_input = input("Introduce el distrito (ej. Bronx, Brooklyn, Manhattan): ").strip()
                    cocina_input = input("Introduce el tipo de cocina (ej. Hamburguesas, Pastelería): ").strip()

                    if len(distrito_input) > 0 and len(cocina_input) > 0:
                        pipeline = [
                            # Condición 1 y 2: Filtrar por distrito Y tipo de cocina (ignorando mayúsculas/minúsculas)
                            {
                                "$match": {
                                    "distrito": {"$regex": f"^{distrito_input}$", "$options": "i"},
                                    "tipo_cocina": {"$regex": f"^{cocina_input}$", "$options": "i"}
                                }
                            },
                            # Descomponemos las inspecciones para poder ver cada puntuación individualmente
                            {"$unwind": "$inspecciones"},
                            # Ordenamos por puntuación de mayor a menor (-1) para ver la peor nota arriba
                            {"$sort": {"inspecciones.puntuacion": -1}},
                            # Nos quedamos solo con el primero (el que tiene la peor puntuación)
                            {"$limit": 1}
                        ]

                        resultados = conexion.obtenerAgregacion(nombreColeccion, pipeline)

                        if resultados:
                            peor = resultados[0]
                            print("\n--- RESULTADO DE LA BÚSQUEDA ---")
                            print(f"Restaurante: {peor['nombre']}")
                            print(f"Distrito: {peor['distrito']}")
                            print(f"Tipo de cocina: {peor['tipo_cocina']}")
                            print(f"PEOR PUNTUACIÓN REGISTRADA: {peor['inspecciones']['puntuacion']}")
                            print(f"CALIFICACIÓN: {peor['inspecciones']['calificacion']}")
                        else:
                            print(f"No se encontraron restaurantes de tipo '{cocina_input}' en '{distrito_input}'.")
                    else:
                        print("ERROR: Debes introducir ambos datos para la consulta.")
                else:
                    print("Error: Conecta primero (Opción 1).")
                
            case "9":
                # Borrar todos los documentos siempre que se haya establecido la conexión con la base de datos.
                print("\n9 - Borrar todos los documentos de la colección")
                if conexion is not None and conexion.db is not None:
                    # Pedimos confirmación al usuario
                    confirmar = input("¿Estás seguro de que quieres borrar TODOS los documentos? (y/n): ").lower()
                    
                    if confirmar == 'y':
                        # Llamamos al método y guardamos cuántos se han borrado
                        num_borrados = conexion.borrarDocumentosColeccion(nombreColeccion)
                        print(f"Operación realizada con éxito.")
                        print(f"Número de documentos borrados: {num_borrados}")
                    else:
                        print("Operación cancelada por el usuario.")
                else:
                    print("Error: Primero debes abrir la conexión (Opción 1).")

            case "10":
                # Cerrar conexión siempre que se haya establecido la misma anteriormente.
                print("\n10 - Cerrando conexión...")
                if conexion is not None:
                    conexion.cerrarConexion()
                    # Importante: no borramos el objeto 'conexion', solo lo "limpiamos"
                else:
                    print("Aviso: La conexión ya estaba cerrada o nunca se abrió.")
                
            case _:
                 print("Opción no válida, intenta de nuevo.")
            

if __name__ == "__main__":
    main()    