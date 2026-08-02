# app/bikes/router.py
from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.bikes import models, schemas
from app.errors import ResourceNotFoundException

routes = APIRouter(
    prefix="/bikes",
    tags=["Bikes"]
)

# 1. CREAR UNA BICICLETA (POST)
@routes.post("/", response_model=schemas.BikeResponse, status_code=status.HTTP_201_CREATED)
def create_bike(bike: schemas.BikeCreate, db: Session = Depends(get_db)):
    # Validar si el número de serie ya está registrado
    db_bike = db.query(models.Bike).filter(models.Bike.numero_serie == bike.numero_serie).first()
    if db_bike:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="El número de serie ya está registrado en el sistema."
        )
    
    # Crear la nueva instancia del modelo
    new_bike = models.Bike(**bike.model_dump())
    db.add(new_bike)
    db.commit()
    db.refresh(new_bike)
    return new_bike

# 2. OBTENER TODAS LAS BICICLETAS (GET)
@routes.get("/", response_model=List[schemas.BikeResponse])
def get_all_bikes(db: Session = Depends(get_db)):
    return db.query(models.Bike).all()

# 3. OBTENER UNA BICICLETA POR ID (GET)
@routes.get("/{bike_id}", response_model=schemas.BikeResponse)
def get_bike_by_id(bike_id: int, db: Session = Depends(get_db)):
    bike = db.query(models.Bike).filter(models.Bike.id == bike_id).first()
    if not bike:
        raise ResourceNotFoundException(detail=f"La bicicleta con ID {bike_id} no existe.")
    return bike

# 4. ACTUALIZAR UNA BICICLETA (PUT)
@routes.put("/{bike_id}", response_model=schemas.BikeResponse)
def update_bike(bike_id: int, bike_update: schemas.BikeUpdate, db: Session = Depends(get_db)):
    db_bike = db.query(models.Bike).filter(models.Bike.id == bike_id).first()
    if not db_bike:
        raise ResourceNotFoundException(detail=f"La bicicleta con ID {bike_id} no existe.")
    
    # Convertir el esquema a diccionario ignorando los valores nulos (no enviados)
    update_data = bike_update.model_dump(exclude_unset=True)
    
    for key, value in update_data.items():
        setattr(db_bike, key, value)
        
    db.commit()
    db.refresh(db_bike)
    return db_bike

# 4.5 ACTUALIZAR PARCIALMENTE UNA BICICLETA (PATCH)
@routes.patch("/{bike_id}", response_model=schemas.BikeResponse) # Asegúrate de que tu esquema se llame así
def patch_bike(bike_id: int, bike_update: schemas.BikeUpdate, db: Session = Depends(get_db)):
    db_bike = db.query(models.Bike).filter(models.Bike.id == bike_id).first()
    if not db_bike:
        raise ResourceNotFoundException(detail=f"La bicicleta con ID {bike_id} no existe.")
    
    update_data = bike_update.model_dump(exclude_unset=True)
    
    if not update_data:
        raise HTTPException(status_code=400, detail="No se proporcionaron campos para actualizar.")
    
    for key, value in update_data.items():
        setattr(db_bike, key, value)
        
    db.commit()
    db.refresh(db_bike)
    return db_bike


# 5. ELIMINAR UNA BICICLETA (DELETE)
@routes.delete("/{bike_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_bike(bike_id: int, db: Session = Depends(get_db)):
    db_bike = db.query(models.Bike).filter(models.Bike.id == bike_id).first()
    if not db_bike:
        raise ResourceNotFoundException(detail=f"La bicicleta con ID {bike_id} no existe.")
    
    db.delete(db_bike)
    db.commit()
    return None