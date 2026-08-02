from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from typing import List, Optional
from app.database import get_db
from app.rentals import models, schemas
from app.bikes.models import Bike
from app.users.models import User
from app.errors import ResourceNotFoundException

routes = APIRouter(prefix="/rentals", tags=["Rentals"])

@routes.get("/", response_model=List[schemas.RentalResponse], summary="Get All Rentals")
def get_rentals(status: Optional[str] = None, db: Session = Depends(get_db)):
    # 1. Preparamos la consulta base
    query = db.query(models.Rental)
    
    # 2. Si el cliente envía el parámetro ?status=..., filtramos los resultados
    if status:
        query = query.filter(models.Rental.status == status)
        
    return query.all()

@routes.post("/", response_model=schemas.RentalResponse, status_code=status.HTTP_201_CREATED)
def create_rental(rental: schemas.RentalCreate, db: Session = Depends(get_db)):
    # 1. Validar si el usuario existe
    user = db.query(User).filter(User.id == rental.user_id).first()
    if not user:
        raise ResourceNotFoundException(detail=f"El usuario con ID {rental.user_id} no existe.")

    # 2. Validar si la bicicleta existe
    bike = db.query(Bike).filter(Bike.id == rental.bike_id).first()
    if not bike:
        raise ResourceNotFoundException(detail=f"La bicicleta con ID {rental.bike_id} no existe.")

    # 3. Validar coherencia de tiempos
    if rental.end_time <= rental.start_time:
        raise HTTPException(status_code=400, detail="La fecha/hora de fin debe ser posterior a la de inicio.")

    # 4. REGLA DE NEGOCIO: Calcular el precio total dinámicamente por horas
    duration = rental.end_time - rental.start_time
    hours = duration.total_seconds() / 3600
    total_price = round(hours * bike.tarifa_por_hora, 2)

    # 5. Guardar la nueva renta
    db_rental = models.Rental(
        user_id=rental.user_id,
        bike_id=rental.bike_id,
        start_time=rental.start_time,
        end_time=rental.end_time,
        total_price=total_price,
        status="active"
    )
    db.add(db_rental)
    db.commit()
    db.refresh(db_rental)
    return db_rental


@routes.get("/{rental_id}", response_model=schemas.RentalResponse)
def get_rental(rental_id: int, db: Session = Depends(get_db)):
    rental = db.query(models.Rental).filter(models.Rental.id == rental_id).first()
    if not rental:
        raise ResourceNotFoundException(detail=f"La renta con ID {rental_id} no existe.")
    return rental

@routes.patch("/{rental_id}", response_model=schemas.RentalResponse)
def patch_rental(rental_id: int, rental_update: schemas.RentalUpdate, db: Session = Depends(get_db)):
    db_rental = db.query(models.Rental).filter(models.Rental.id == rental_id).first()
    if not db_rental:
        raise ResourceNotFoundException(detail=f"La renta con ID {rental_id} no existe.")
    
    update_data = rental_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_rental, key, value)
    
    # Si modificaron tiempos, recalculamos el precio
    if "start_time" in update_data or "end_time" in update_data:
        bike = db.query(Bike).filter(Bike.id == db_rental.bike_id).first()
        duration = db_rental.end_time - db_rental.start_time
        hours = duration.total_seconds() / 3600
        db_rental.total_price = round(hours * bike.tarifa_por_hora, 2)

    db.commit()
    db.refresh(db_rental)
    return db_rental

@routes.delete("/{rental_id}")
def delete_rental(rental_id: int, db: Session = Depends(get_db)):
    rental = db.query(models.Rental).filter(models.Rental.id == rental_id).first()
    if not rental:
        raise ResourceNotFoundException(detail=f"La renta con ID {rental_id} no existe.")
    db.delete(rental)
    db.commit()
    return {"success": True, "message": "Registro de renta eliminado."}