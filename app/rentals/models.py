import uuid
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

def generate_rental_code():
    # Genera un código automático único estilo: ECO-A1B2C3
    return f"ECO-{uuid.uuid4().hex[:6].upper()}"

class Rental(Base):
    __tablename__ = "rentals"

    id = Column(Integer, primary_key=True, index=True)
    rental_code = Column(String, unique=True, index=True, default=generate_rental_code)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    bike_id = Column(Integer, ForeignKey("bikes.id", ondelete="CASCADE"), nullable=False)
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    total_price = Column(Float, nullable=False)  # Calculado automáticamente por el backend
    status = Column(String, default="active")    # Valores: active, completed, cancelled

    # Relaciones ORM para hacer consultas cruzadas fácilmente
    user = relationship("User")
    bike = relationship("Bike")