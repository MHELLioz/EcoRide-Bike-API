# app/main.py
import os
from fastapi import FastAPI
from dotenv import load_dotenv

from app.users.routes import routes as users_routes
from app.rentals.routes import routes as rentals_routes
from app.bikes.routes import routes as bikes_routes

# Carga el archivo .env
load_dotenv()

# Leemos las variables directamente usando el módulo os
app_title = os.getenv("APP_TITLE", "EcoRide Bike Rental API")
debug_mode = os.getenv("DEBUG", "true").lower() == "true"
enable_docs = os.getenv("ENABLE_DOCS", "true").lower() == "true"

docs_url = "/docs" if enable_docs else None

app = FastAPI(
    title=app_title,
    version="1.0.0",
    docs_url=docs_url,
    debug=debug_mode
)


app.include_router(users_routes, prefix="/api/v1")
app.include_router(rentals_routes, prefix="/api/v1")
app.include_router(bikes_routes, prefix="/api/v1")

@app.get("/", tags=["Root"])
def read_root():
    return {
        "status": "EcoRide API online",
        "environment": os.getenv("APP_ENV", "development")
    }