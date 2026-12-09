from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

class MongoDBConector:
    """Clase para manejar la conexión a MongoDB con autenticación."""
    
    def __init__(self, host, puerto, usuario, password, bbddAuth, bbdd):
        """
        Inicializa la conexión con MongoDB.
        :param host: Dirección del servidor MongoDB 
        :param puerto: Puerto de conexión (ej. 27017)
        :param usuario: Nombre de usuario de autenticación
        :param password: Contraseña del usuario
        :param bbddAuth: Base de datos de la autenticación
        :param bbdd: Nombre de la base de datos a la que se quiere conectar
        """
        self.host = host
        self.puerto = puerto
        self.usuario = usuario
        self.password = password
        self.bbddAuth = bbddAuth
        self.bbdd = bbdd
        self.cliente = None
        self.db = None

    def conectar(self):
        """Establece conexión con la base de datos MongoDB."""
        try:
            # Crear URI de conexión con autenticación
            uri = f"mongodb://{self.usuario}:{self.password}@{self.host}:{self.puerto}/{self.bbddAuth}"
            
            # Conectar al cliente
            self.cliente = MongoClient(uri)
            
            # Seleccionar la base de datos
            self.db = self.cliente[self.bbdd]

            # Verificar conexión
            self.cliente.admin.command("ping")
            print("Conexión exitosa a MongoDB")

        except ConnectionFailure as e:
            print(f"Error de conexión: {e}")

    def cerrarConexion(self):
        """Cierra la conexión con MongoDB de forma segura."""
        if self.cliente is not None:
            self.cliente.close()
            self.cliente = None
            self.db = None
            print(">>> Conexión con MongoDB cerrada correctamente.")
        else:
            print(">>> No hay ninguna conexión activa para cerrar.")
    
    # Al método le puedes añadir los parámetros que consideres
    def insertarDocumentosColeccion(self, nombreColeccion, listaDocumentos):
        """Inserta una lista de documentos y devuelve sus IDs."""
        try:
            coleccion = self.db[nombreColeccion]
            resultado = coleccion.insert_many(listaDocumentos)
            return resultado.inserted_ids
        except Exception as e:
            print(f"Error al insertar: {e}")
            return []
        
    # Al método le puedes añadir los parámetros que consideres
    def contarDocumentosColeccion(self, nombreColeccion):
        """Devuelve el número de documentos en la colección."""
        try:
            coleccion = self.db[nombreColeccion]
            return coleccion.count_documents({})
        except Exception as e:
            print(f"Error al contar: {e}")
            return 0
        
    # Al método le puedes añadir los parámetros que consideres
    def consultarDocumentos(self, nombreColeccion, filtro):
        """Devuelve un cursor con todos los documentos que cumplen una condición."""
        try:
            coleccion = self.db[nombreColeccion]
            # Usamos .find(filtro) para buscar
            cursor = coleccion.find(filtro)
            return cursor
        except Exception as e:
            print(f"Error al consultar documentos: {e}")
            return None
        
    # Al método le puedes añadir los parámetros que consideres
    def encontrarDocumento(self, nombreColeccion, filtro):
        """Busca un solo documento. Devuelve el documento o None."""
        coleccion = self.db[nombreColeccion]
        return coleccion.find_one(filtro)

    # Al método le puedes añadir los parámetros que consideres
    def insertarEnLista(self, nombreColeccion, filtro, nombreLista, nuevoElemento):
        """Añade un elemento a una lista dentro de un documento ($push)."""
        try:
            coleccion = self.db[nombreColeccion]
            # $push añade el objeto a la lista de inspecciones sin borrar las anteriores
            resultado = coleccion.update_one(filtro, {"$push": {nombreLista: nuevoElemento}})
            return resultado.modified_count > 0
        except Exception as e:
            print(f"Error al insertar en lista: {e}")
            return False

    # Al método le puedes añadir los parámetros que consideres
    def obtenerAgregacion(self, nombreColeccion, pipeline):
        """Devuelve una lista con el resultado de la agregación."""
        try:
            coleccion = self.db[nombreColeccion]
            # Ejecutamos la agregación y convertimos el resultado en una lista
            resultado = list(coleccion.aggregate(pipeline))
            return resultado
        except Exception as e:
            print(f"Error en la agregación: {e}")
            return []

    
    # Al método le puedes añadir los parámetros que consideres
    def borrarDocumentosColeccion(self, nombreColeccion):
        """Borra todos los documentos de la colección y devuelve el número de documentos borrados."""
        try:
            coleccion = self.db[nombreColeccion]
            # .delete_many({}) con un diccionario vacío borra TODO
            resultado = coleccion.delete_many({})
            return resultado.deleted_count
        except Exception as e:
            print(f"Error al borrar documentos: {e}")
            return 0

    

