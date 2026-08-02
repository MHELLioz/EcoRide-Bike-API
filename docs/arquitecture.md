```text
backend-fastapi-EcorideAPI/
├── app/
│   ├── __init__.py
│   ├── database.py       # Conexión a la base de datos y dependencias de sesión
│   ├── main.py           # Archivo central de la API y registro de routers
│   ├── errors.py         # Manejo centralizado de excepciones personalizadas
│   │
│   ├── bikes/            # Módulo de Bicicletas
│   │   ├── __init__.py
│   │   ├── models.py     # Tabla Bike (SQLAlchemy)
│   │   ├── schemas.py    # Validación Pydantic para Bicicletas
│   │   └── routes.py     # Endpoints de CRUD para Bicicletas
│   │
│   └── users/            # Módulo de Usuarios (Clientes)
│       ├── __init__.py
│       ├── models.py     # Tabla User (SQLAlchemy)
│       ├── schemas.py    # Validación Pydantic con EmailStr para Usuarios
│       └── routes.py     # Endpoints de CRUD para Usuarios
```

Notas actuales del módulo users:

- `email` se valida estrictamente en la capa de esquemas mediante `EmailStr` (pydantic-core) antes de procesar el request.
- Se implementa una restricción de unicidad (`unique=True`) tanto en base de datos como en la ruta POST, evitando registros duplicados.
- `is_active` se inicializa automáticamente en `True` por defecto.
- `fecha_registro` se genera dinámicamente en el backend delegando al servidor de base de datos a través de `func.now()`.

Notas actuales del módulo bikes:

- `numero_serie` funciona como identificador operacional único de cada unidad e incluye un índice para acelerar búsquedas.
- `tarifa_por_hora` se almacena como un valor numérico de precisión para permitir cálculos financieros exactos en futuras etapas de rentas.

Notas actuales del módulo rentals:

- `rental_code` se genera automáticamente en el backend usando UUID con el prefijo `ECO-` (ej. `ECO-A1B2C3`) y es único e indexado.
- `status` se almacena como string con tres estados permitidos por la lógica del negocio:
    - `active` (por defecto al crear)
    - `completed`
    - `cancelled`
- `total_price` se calcula automáticamente en el backend sin que el cliente intervenga:
    - `horas = (end_time - start_time).total_seconds() / 3600`
    - `total_price = horas * bike.tarifa_por_hora`
- El endpoint de listado (`GET /`) incluye un parámetro opcional de búsqueda (`?status=...`) para filtrar las rentas en la base de datos.
- Se implementa validación de coherencia de fechas: la fecha de fin no puede ser anterior o igual a la de inicio.


Cadena de migraciones actual:

- `4e11cacc3578_initial_bikes_migration.py` -> `bikes`
- `7c961f4e1d0b_crear_tabla_users.py` -> `users`
- `62d2a5d13b57_crear_tabla_rentals.py ` -> `rentals`