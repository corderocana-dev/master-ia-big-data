# MongoDB · Gestión de restaurantes

Aplicación de consola en Python que gestiona una colección de restaurantes en **MongoDB**.

**Funcionalidades**
- Carga masiva de documentos desde `restaurantes.json`.
- Búsqueda por código postal y por nombre o distrito, con expresiones regulares.
- Número de restaurantes por tipo de cocina, con el *aggregation pipeline*.
- Los 5 restaurantes con mejor calificación media.
- Alta de nuevas inspecciones y borrado de documentos.

`MongoDBConector.py` encapsula la conexión con **PyMongo**.

**Cómo usarlo**
```bash
pip install pymongo
# Datos de conexión por variables de entorno
export MONGO_HOST=localhost MONGO_USER=usuario MONGO_PASSWORD=contraseña
python restaurante.py
```

**Tecnologías:** MongoDB · Python · PyMongo
