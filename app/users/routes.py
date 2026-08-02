from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.users import models, schemas
from app.errors import ResourceNotFoundException

routes = APIRouter(
    prefix="/users",
    tags=["Users"]
)

# 1. CREAR UN USUARIO (POST)
@routes.post("/", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    # Validar si el email ya está registrado
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="El correo electrónico ya está registrado en el sistema."
        )
    
    new_user = models.User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# 2. OBTENER TODOS LOS USUARIOS (GET)
@routes.get("/", response_model=List[schemas.UserResponse])
def get_all_users(db: Session = Depends(get_db)):
    return db.query(models.User).all()

# 3. OBTENER UN USUARIO POR ID (GET)
@routes.get("/{user_id}", response_model=schemas.UserResponse)
def get_user_by_id(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise ResourceNotFoundException(detail=f"El usuario con ID {user_id} no existe.")
    return user

# 4. ACTUALIZAR UN USUARIO (PUT)
@routes.put("/{user_id}", response_model=schemas.UserResponse)
def update_user(user_id: int, user_update: schemas.UserUpdate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        raise ResourceNotFoundException(detail=f"El usuario con ID {user_id} no existe.")
    
    update_data = user_update.model_dump(exclude_unset=True)
    
    for key, value in update_data.items():
        setattr(db_user, key, value)
        
    db.commit()
    db.refresh(db_user)
    return db_user

# 4.5 ACTUALIZAR PARCIALMENTE UN USUARIO (PATCH)
@routes.patch("/{user_id}", response_model=schemas.UserResponse)
def patch_user(user_id: int, user_update: schemas.UserUpdate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        raise ResourceNotFoundException(detail=f"El usuario con ID {user_id} no existe.")
    
    # exclude_unset=True es el truco mágico de Pydantic para PATCH:
    # solo toma los campos que el cliente envió explícitamente en el JSON
    update_data = user_update.model_dump(exclude_unset=True)
    
    if not update_data:
        raise HTTPException(status_code=400, detail="No se proporcionaron campos para actualizar.")

    for key, value in update_data.items():
        setattr(db_user, key, value)
        
    db.commit()
    db.refresh(db_user)
    return db_user

# 5. ELIMINAR UN USUARIO (DELETE)
@routes.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        raise ResourceNotFoundException(detail=f"El usuario con ID {user_id} no existe.")
    
    db.delete(db_user)
    db.commit()
    return None