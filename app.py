import os
from dotenv import load_dotenv
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt

# Cargar variables de entorno (busca .env en la carpeta actual)
load_dotenv()

app = Flask(__name__)

# --- Configuración de Flask ---
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')

# Construir la URI de la base de datos (SQLAlchemy)
DB_USER = os.getenv('DB_USER')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_HOST = os.getenv('DB_HOST')
DB_NAME = os.getenv('DB_NAME')

# Aseguramos el puerto estándar (3306) directamente en la cadena por robustez.
# Formato: mysql+mysqlconnector://user:password@host:port/dbname
app.config['SQLALCHEMY_DATABASE_URI'] = \
    f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:3306/{DB_NAME}"

# Deshabilitar seguimiento de modificaciones para evitar advertencias
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializar extensiones
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)

# Modelo de Usuario
class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    
    # Relación: Un Usuario tiene muchas Tareas. 
    tasks = db.relationship('Task', backref='user', lazy='dynamic')

    # Método para cifrar la contraseña
    def set_password(self, password):
        self.password_hash = bcrypt.generate_password_hash(password).decode('utf-8')

    # Método para verificar la contraseña
    def check_password(self, password):
        return bcrypt.check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'

# Modelo de Tarea
class Task(db.Model):
    __tablename__ = 'tasks'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text)
    status = db.Column(db.String(20), default='PENDING', nullable=False) # PENDING, IN_PROGRESS, COMPLETED
    
    # Clave Externa: Vincula la tarea a un usuario específico
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    def __repr__(self):
        return f'<Task {self.title}>'

# Ruta de login
@app.route('/login', methods=['POST'])
def login():
    # Obtener los datos del cuerpo de la solicitud (username y password)
    username = request.json.get('username')
    password = request.json.get('password')

    # Buscar al usuario en la base de datos
    user = User.query.filter_by(username=username).first()

    # Verificar si el usuario existe y la contraseña es correcta
    if user and user.check_password(password):
        return jsonify({"message": "Login successful!"}), 200
    else:
        return jsonify({"message": "Invalid username or password!"}), 401

# Ruta principal
@app.route('/')
def home():
    return "Task Manager API is running!"

# Ruta para obtener todas las tareas (GET)
@app.route('/tasks', methods=['GET'])
def get_tasks():
    # Obtener todas las tareas de la base de datos
    tasks = Task.query.all()

    # Convertir las tareas a un formato de lista JSON
    tasks_list = [{"id": task.id, "title": task.title, "description": task.description, "status": task.status} for task in tasks]

    return jsonify({"tasks": tasks_list}), 200

# Ruta para crear una nueva tarea (POST)
@app.route('/tasks', methods=['POST'])
def create_task():
    # Obtener los datos del cuerpo de la solicitud (title y description)
    title = request.json.get('title')
    description = request.json.get('description')

    # Verificar que ambos campos estén presentes
    if not title or not description:
        return jsonify({"message": "Title and description are required!"}), 400

    # Crear una nueva tarea y asignarla a un usuario (por ahora asignando user_id=1)
    new_task = Task(title=title, description=description, user_id=1)  # Asegúrate de que user_id esté correcto

    # Agregar la tarea a la base de datos
    db.session.add(new_task)
    db.session.commit()

    return jsonify({"message": "Task created successfully!", "task": new_task.id}), 201

# Ruta para marcar la tarea como completada (PUT /tasks/<int:task_id>/complete)
@app.route('/tasks/<int:task_id>/complete', methods=['PUT'])
def complete_task(task_id):
    # Buscar la tarea en la base de datos
    task = Task.query.get(task_id)
    
    if not task:
        return jsonify({"message": "Task not found!"}), 404

    # Cambiar el estado de la tarea a "COMPLETED"
    task.status = "COMPLETED"
    db.session.commit()

    return jsonify({"message": f"Task {task_id} marked as completed!"}), 200

# Ruta para eliminar una tarea (DELETE /tasks/<int:task_id>)
@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    # Buscar la tarea en la base de datos
    task = Task.query.get(task_id)
    
    if not task:
        return jsonify({"message": "Task not found!"}), 404
    
    # Eliminar la tarea de la base de datos
    db.session.delete(task)
    db.session.commit()

    return jsonify({"message": f"Task {task_id} deleted successfully!"}), 200

# Imprimir las rutas disponibles para depuración
print("Rutas definidas en Flask:")
for rule in app.url_map.iter_rules():
    print(rule)

# Iniciar el servidor
if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Crear tablas si no existen
    
    app.run(debug=True, port=15000)
