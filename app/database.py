# app/database.py
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Carga el archivo .env
load_dotenv()

# Leemos la URL directamente del entorno
DATABASE_URL = os.getenv("DATABASE_URL")

# Configuración estándar de SQLAlchemy
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Dependencia para las rutas
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()