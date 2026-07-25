from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


# Esquema base con campos compartidos
class UserBase(BaseModel):
    nombre: str
    email: EmailStr
    telefono: Optional[str] = None

# Esquema para crear un usuario
class UserCreate(UserBase):
    pass

# Esquema para actualizar un usuario (campos opcionales)
class UserUpdate(BaseModel):
    nombre: Optional[str] = None
    email: Optional[EmailStr] = None
    telefono: Optional[str] = None
    is_active: Optional[bool] = None

# Esquema de respuesta para la API
class UserResponse(UserBase):
    id: int
    is_active: bool
    fecha_registro: datetime

    class Config:
        from_attributes = True