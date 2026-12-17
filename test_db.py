from sqlalchemy import text
from app.core.database import engine

try:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
        print("Connexion PostgreSQL réussie !")

except Exception as e:
    print(f"Erreur de connexion : {e}")