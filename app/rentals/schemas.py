from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# Campos compartidos obligatorios
class RentalBase(BaseModel):
    user_id: int
    bike_id: int
    start_time: datetime
    end_time: datetime

# Esquema para recibir una nueva renta (el cliente NO envía el precio ni el código)
class RentalCreate(RentalBase):
    pass

# Esquema para actualizaciones parciales (PATCH)
class RentalUpdate(BaseModel):
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    status: Optional[str] = None

# Esquema de respuesta para el Swagger / Cliente
class RentalResponse(RentalBase):
    id: int
    rental_code: str
    total_price: float
    status: str

    class Config:
        from_attributes = True