# app/errors.py
from fastapi import HTTPException, status

class ResourceNotFoundException(HTTPException):
    def __init__(self, detail: str = "Recurso no encontrado"):
        super().__init__(status_code=status.HTTP_404_NOT_FOUND, detail=detail)

class BusinessRuleException(HTTPException):
    def __init__(self, detail: str = "No se cumple con las reglas de negocio"):
        super().__init__(status_code=status.HTTP_400_BAD_REQUEST, detail=detail)