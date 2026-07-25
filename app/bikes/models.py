# app/bikes/models.py
from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class Bike(Base):
    __tablename__ = "bikes"

    id = Column(Integer, primary_key=True, index=True)
    modelo = Column(String(100), nullable=False)
    numero_serie = Column(String(50), unique=True, nullable=False, index=True)
    estado = Column(String(20), default="Disponible", nullable=False) # 'Disponible', 'Rentada', 'Mantenimiento'
    tarifa_por_hora = Column(Float, nullable=False)