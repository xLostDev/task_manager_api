📝 Task Manager API

Una API RESTful completa para la gestión de tareas, construida con el framework Flask de Python, autenticación basada en sesiones y persistencia de datos usando MySQL.

🚀 Tecnologías Utilizadas

Lenguaje: Python 3.11+

Framework Web: Flask

Base de Datos: MySQL

ORM: Flask-SQLAlchemy

Autenticación: Flask-Login y Flask-Bcrypt (para hashear contraseñas)

⚙️ Configuración del Proyecto

1. Clonar el Repositorio

git clone <URL_DE_TU_REPOSITORIO>
cd task_manager_api


2. Crear y Activar el Entorno Virtual

python -m venv venv
# En Windows (PowerShell):
.\venv\Scripts\activate


3. Instalar Dependencias

pip install -r requirements.txt


4. Configurar la Base de Datos

Crea una base de datos MySQL (por ejemplo, task_manager_db).

Crea un archivo llamado .env en la raíz del proyecto y añade tus credenciales. No subas este archivo a GitHub.

# Contenido de .env
SECRET_KEY="TU_CLAVE_SECRETA"
DB_USER=root
DB_PASSWORD=tu_contraseña
DB_HOST=127.0.0.1
DB_NAME=task_manager_db


5. Ejecutar la Aplicación

Ejecuta la API. Esto creará automáticamente las tablas users y tasks en tu base de datos si no existen.

python -m flask run


La API se ejecutará en http://127.0.0.1:15000

🔒 Endpoints de la API

Categoría

Método

Ruta

Descripción

Body (JSON)

Protección

AUTH

POST

/register

Crea una nueva cuenta.

{"username": "", "password": ""}

Pública

AUTH

POST

/login

Inicia sesión y establece la cookie de sesión.

{"username": "", "password": ""}

Pública

AUTH

POST

/logout

Cierra la sesión activa.

N/A

Logeado

SESIÓN

GET

/status

Verifica si el usuario está activo.

N/A

Pública

CRUD

POST

/tasks

Crea una nueva tarea.

{"title": "", "description": ""}

Logeado

CRUD

GET

/tasks

Obtiene todas las tareas del usuario.

N/A

Logeado

CRUD

GET

/tasks/<id>

Obtiene una tarea específica.

N/A

Logeado

CRUD

PUT

/tasks/<id>

Actualiza una tarea (título, descripción o status).

{"status": "COMPLETED"}

Logeado

CRUD

DELETE

/tasks/<id>

Elimina una tarea.

N/A

Logeado