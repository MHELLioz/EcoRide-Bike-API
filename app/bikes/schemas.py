# app/bikes/schemas.py
from pydantic import BaseModel, Field
from typing import Optional

# Esquema base con los atributos comunes
class BikeBase(BaseModel):
    modelo: str = Field(..., max_length=100, examples=["Ruta Trek Domane"])
    numero_serie: str = Field(..., max_length=50, examples=["TRK-12345-XYZ"])
    estado: str = Field(default="Disponible", examples=["Disponible", "Rentada", "Mantenimiento"])
    tarifa_por_hora: float = Field(..., gt=0, examples=[5.50])

# Esquema para cuando alguien CREA una bicicleta (POST)
class BikeCreate(BikeBase):
    pass

# Esquema para cuando alguien ACTUALIZA una bicicleta (PUT)
# Permite que todos los campos sean opcionales por si solo quieren cambiar uno
class BikeUpdate(BaseModel):
    modelo: Optional[str] = Field(None, max_length=100)
    numero_serie: Optional[str] = Field(None, max_length=50)
    estado: Optional[str] = Field(None, examples=["Disponible", "Rentada", "Mantenimiento"])
    tarifa_por_hora: Optional[float] = Field(None, gt=0)

# Esquema para las RESPUESTAS de la API (Lo que ve el usuario)
class BikeResponse(BikeBase):
    id: int

    # Configuración para que Pydantic pueda leer modelos de SQLAlchemy directamente
    class Config:
        from_attributes = True