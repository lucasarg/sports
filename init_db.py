from app import create_app, db
from app.models import Team, Player  # Import models to register them with SQLAlchemy

# Create the Flask app
app = create_app()

# Run within the Flask application context
with app.app_context():
    db.drop_all()  # Drop all tables in the database
    db.create_all()  # Create all tables defined in models.py
    print("📦 Database recreated from scratch.")
