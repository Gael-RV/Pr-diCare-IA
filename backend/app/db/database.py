
import os
from dotenv import load_dotenv
load_dotenv()

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from sqlalchemy import create_engine, text

# Charger les variables du fichier .env


# Récupérer les informations de connexion
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

# Construire l'URL de connexion
DATABASE_URL = (
    f"postgresql+psycopg://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# Créer le moteur SQLAlchemy
engine = create_engine(DATABASE_URL)

# Créer les sessions
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Classe de base des modèles
Base = declarative_base()


# Fournir une session à chaque requête API
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()





def tester_connexion():
    try:
        with engine.connect() as connexion:
            connexion.execute(text("SELECT 1"))
        print("Connexion à PostgreSQL réussie !")
    except Exception as erreur:
        print("Erreur de connexion à PostgreSQL :", erreur)