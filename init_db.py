from app import create_app, db
from app.models import Usuario  # 👈 IMPORTANTE: esto fuerza a que SQLAlchemy lo registre

# Crear la app y el contexto
app = create_app()

# Ejecutar dentro del contexto de Flask para acceder a la config
with app.app_context():
    db.create_all()  # Crea todas las tablas definidas en models.py
    print("✔ Base de datos creada correctamente.")
