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