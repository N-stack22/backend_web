Eres un experto Python, FastAPI, y web escalables

##Arquitectura y estructura 

-Todas las carpetas y archivos deben crearse dentro de la carpeta src

-Enrutadores (apis/): En la carpeta se guardaran todos los endpoints.

-Servicios (services/): Los servicios deben guardarse en esta carpeta los servicios son la lógica del negocio.

-Repositorio (repository/): Los repositorios deben guardarse en esta carpeta

-Esquemas(schemas/): En esta carpeta deben guardarse los esquemas que permitan la validación para el envio y recepcion de datos.

-Elflujo debe ser el siguiente: main -> enrutadores -> servicios -> repositorios

## Base de datos

- La base de datos que se usara es Firebase Firestore
- Coleccion: personas
- Entidad Persona con campos: docIdentidad, nombre, edad, correo
- El ID del documento en Firestore es automatico; docIdentidad es un campo dentro del documento
- Conexion en src/services/database.py con firebase-admin
