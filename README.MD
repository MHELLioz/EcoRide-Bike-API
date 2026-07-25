# First Project - FastAPI EcoRide Bike Rental API

Proyecto backend construido con FastAPI para exponer una API REST de gestión de renta de bicicletas con tres módulos funcionales: bicicletas, usuarios y rentas.

## Estado actual

Actualmente el proyecto implementa:

- API REST con FastAPI.
- CRUD completo para `bikes` (y estructura preparada para `users` y `rentals`).
- Persistencia con SQLAlchemy sobre PostgreSQL.
- Migraciones versionadas con Alembic.
- Configuración directa por variables de entorno sin archivos intermedios.
- Ejecución local aislada con Docker y Docker Compose (mapeo de puerto personalizado para desarrollo).
- Manejo centralizado de errores de dominio.

## Stack

- Python 3.11
- FastAPI
- Uvicorn
- SQLAlchemy
- Pydantic v2
- PostgreSQL
- Alembic
- python-dotenv
- Docker / Docker Compose

## Estructura principal

```text
app/
    main.py                # Punto de entrada de FastAPI y registro de routers
    database.py            # Conexión directa a entorno, motor y sesión de SQLAlchemy
    errors.py              # Excepciones personalizadas de la API (ResourceNotFoundException)
    bikes/
        models.py          # Modelo SQLAlchemy para la tabla de bicicletas
        schemas.py         # Esquemas Pydantic v2 de validación para bicicletas
        routes.py          # Endpoints CRUD de bicicletas
    users/
        models.py          # Modelo SQLAlchemy de usuarios (Próximamente)
        schemas.py         # Esquemas Pydantic de usuarios (Próximamente)
        routes.py          # Endpoints CRUD de usuarios (Próximamente)
    rentals/
        models.py          # Modelo SQLAlchemy de rentas (Próximamente)
        schemas.py         # Esquemas Pydantic de rentas (Próximamente)
        routes.py          # Endpoints CRUD de rentas (Próximamente)
alembic/
    env.py
    script.py.mako
    versions/
        6a89b3f721e2_initial_bikes_migration.py
docs/
    arquitecture.md
    proyecto-actual.md
Dockerfile
docker-compose.yml
requirements.txt
.env
.gitignore
```
## Endpoints disponibles
La aplicación registra los routes bajo el prefijo /api/v1:

GET / Estado básico de la aplicación y entorno actual.

Bicicletas (Bikes):

POST /api/v1/bikes/ Registro de una nueva bicicleta.

GET /api/v1/bikes/ Listado completo de bicicletas.

GET /api/v1/bikes/{bike_id} Obtener detalle de una bicicleta específica.

PUT /api/v1/bikes/{bike_id} Actualización parcial o total de una bicicleta.

DELETE /api/v1/bikes/{bike_id} Eliminación física de una bicicleta.

## Reglas de negocio implementadas
Bicicletas:

El número de serie (numero_serie) debe ser único en el sistema.

modelo y numero_serie son campos obligatorios y no pueden estar vacíos.

La tarifa por hora (tarifa_por_hora) debe ser estrictamente mayor que 0 (gt=0).

Estados permitidos de forma nativa: Disponible, Rentada, Mantenimiento.

## Configuración
Variables de entorno usadas en el proyecto (gestionadas en el archivo .env local):

DATABASE_URL

APP_ENV

APP_TITLE

DEBUG

ENABLE_DOCS

POSTGRES_USER

POSTGRES_PASSWORD

POSTGRES_DB

## Ejecución con Docker Compose
Para construir las imágenes e iniciar los contenedores del ecosistema:

Bash
docker compose up --build
La API queda expuesta en http://localhost:8000 y PostgreSQL queda accesible externamente en el puerto localhost:5434 (para evitar conflictos de puertos locales con otras instancias nativas).

Documentación interactiva
Si ENABLE_DOCS está habilitado en las variables de entorno, FastAPI expone automáticamente:

Swagger UI: /docs

ReDoc: /redoc

Especificación estructurada: /openapi.json