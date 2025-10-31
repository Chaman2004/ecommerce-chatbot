import os
import sys

# Add the project root to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app, db
from utils.database_seeder import DatabaseSeeder

def seed_database():
    """Seed the database with initial data"""
    config_name = os.environ.get("FLASK_ENV", "development")
    app = create_app(config_name)

    with app.app_context():
        seeder = DatabaseSeeder(db)
        seeder.seed_products()

if __name__ == "__main__":
    seed_database()
