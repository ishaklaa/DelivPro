from sqlalchemy import text
from app.core.database import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version()"))
        print(result.fetchone())
        print("Connexion réussie !")
except Exception as e:
    print("Erreur de connexion :", e)