# seed_data.py

from app import create_app, db
from app.models import Team, Player
import random

# 🔧 Crear la app y contexto de aplicación para poder acceder a db
app = create_app()
app.app_context().push()

# 🧹 Limpiar datos previos si querés (¡tené cuidado!)
# db.drop_all()
# db.create_all()

# 📋 Equipos de ejemplo
teams_data = [
    {"name": "Thunder FC", "city": "Sydney"},
    {"name": "Mountain Lions", "city": "Melbourne"},
    {"name": "River Plate Juniors", "city": "Bahía Blanca"},
    {"name": "Coastal Sharks", "city": "Perth"},
    {"name": "Capital Eagles", "city": "Canberra"},
]

# ⚽ Jugadores de ejemplo
players_data = [
    {"name": "Lucas Romero", "position": "Midfielder", "age": 27},
    {"name": "Juan Pérez", "position": "Forward", "age": 23},
    {"name": "Tomás Díaz", "position": "Defender", "age": 30},
    {"name": "Sebastián Gómez", "position": "Goalkeeper", "age": 25},
    {"name": "Mateo Fernández", "position": "Forward", "age": 20},
    {"name": "Lautaro Morales", "position": "Midfielder", "age": 28},
]

# 🔨 Insertar equipos
print("📦 Adding teams...")
for team in teams_data:
    t = Team(name=team["name"], city=team["city"])
    db.session.add(t)

db.session.commit()

# Obtener todos los equipos para asignar jugadores aleatoriamente
all_teams = Team.query.all()

# 🔨 Insertar jugadores y asignarlos a equipos aleatoriamente (si tenés relación)
print("⚽ Adding players...")
for pdata in players_data:
    player = Player(
        name=pdata["name"],
        position=pdata["position"],
        age=pdata["age"]
        # team_id=random.choice(all_teams).id  # si tenés relación con Team
    )
    db.session.add(player)

db.session.commit()
print("✅ Done!")
