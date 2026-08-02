#   Proyecto Actual - Descripción Técnica (EcoRide API)
## Objetivo actual
El repositorio implementa una API backend para la gestión de un sistema de renta de bicicletas con dos módulos funcionales activos:

- `bikes`

- `users`

- `rentals`

El documento describe exclusivamente lo implementado hoy en código.

## Resumen técnico

- **Framework HTTP:** FastAPI.
- **Servidor ASGI:** Uvicorn.
- **ORM:** SQLAlchemy.
- **Base de datos:** PostgreSQL.
- **Migraciones:** Alembic.
- **Configuración:** Variables de entorno con `python-dotenv`.
- **Validación de datos:** Pydantic (V2) y `email-validator`.
- **Contenedores:** Docker y Docker Compose.

## Componentes actuales

### 1. Punto de entrada de la aplicación
`app/main.py` centraliza:

- Carga automática de variables de entorno del archivo .env.

- Configuración dinámica del título y la documentación interactiva OpenAPI (Swagger).

- Registro del manejador global de excepciones personalizadas.

- Inclusión de routers bajo el prefijo `/api/v1` con arquitectura pluralizada para bikes y users.

### 2. Capa de acceso a datos
`app/database.py` define:

`engine` configurado dinámicamente usando la variable DATABASE_URL.

`SessionLocal` encargado de gestionar las sesiones transaccionales con la base de datos.

`Base` como clase declarativa para el mapeo de modelos ORM.

`get_db()` como generador de dependencias (Depends) por ciclo de vida de cada Request.

### 3. Manejo de errores

`app/errors.py` implementa la jerarquía de excepciones del sistema, incluyendo:

`ResourceNotFoundException` (utilizada cuando no se encuentra un ID específico).

El handler global intercepta estas excepciones y responde en un formato JSON consistente:

```JSON
{
  "success": false,
  "error": "mensaje detallado del error"
}
```
### 4. Módulo bikes
`app/bikes/` contiene el CRUD completo para la administración del inventario de bicicletas.

Modelo `Bike`:

- `id` (PK, Entero)
- `modelo` (String, Obligatorio)
- `numero_serie` (String, Único, Indexado)
- `estado` (String, Estado operativo de la unidad)
- `tarifa_por_hora` (Float/Numeric, Costo de renta)

Rutas activas:

- `POST /api/v1/bikes/`
- `GET /api/v1/bikes/`
- `GET /api/v1/bikes/{bike_id}`
- `PUT /api/v1/bikes/{bike_id}`
- `DELETE /api/v1/bikes/{bike_id}`

### 5. Módulo users
`app/users/` contiene el CRUD completo para el registro y gestión de los clientes del sistema.

Modelo `User`:

- `id` (PK, Entero)
- `nombre` (String, Obligatorio)
- `email` (String, Único, Indexado, Obligatorio)
- `telefono` (String, Opcional)
- `is_active` (Booleano, por defecto True)
- `fecha_registro` (DateTime con Zona Horaria, asignado automáticamente por el servidor de BD)

Rutas activas:

- `POST /api/v1/users/`
- `GET /api/v1/users/`
- `GET /api/v1/users/{user_id}`
- `PUT /api/v1/users/{user_id}`
- `DELETE /api/v1/users/{user_id}`

### 6. Módulo rentals
`app/rentals/` gestiona las transacciones del sistema uniendo usuarios y bicicletas.
Modelo `Rental`:
- `id` (PK)
- `rental_code` (Único, Indexado, autogenerado en backend)
- `user_id` (FK a `users.id`, `ondelete=CASCADE`)
- `bike_id` (FK a `bikes.id`, `ondelete=CASCADE`)
- `start_time` (DateTime)
- `end_time` (DateTime)
- `total_price` (Float, calculado por el backend)
- `status` (String: active, completed, cancelled)

Rutas activas:
- `POST /api/v1/rentals/`
- `GET /api/v1/rentals/` *(Soporta filtro opcional query por status)*
- `GET /api/v1/rentals/{rental_id}`
- `PATCH /api/v1/rentals/{rental_id}` *(Recalcula precio si cambian tiempos)*
- `DELETE /api/v1/rentals/{rental_id}`


## Reglas de negocio implementadas

**Bicicletas:**

- El `numero_serie` es obligatorio y no puede duplicarse. La API valida su existencia previa antes de procesar el registro.

- Estructura CRUD expuesta transparentemente en la documentación automatizada del sistema.

**Usuarios:**

- El `email` es obligatorio y debe cumplir estrictamente con el formato de correo electrónico real (validado en la capa de esquemas mediante EmailStr).

- No se permiten registros duplicados con el mismo correo electrónico (HTTP 400 Bad Request).

- El `estado is_active` se inicializa automáticamente en verdadero (True) al momento de la creación.

**Rentas (Rentals):**
- **Código Automático:** `rental_code` se genera mediante UUID con prefijo corporativo (`ECO-XXXXXX`).
- **Coherencia Temporal:** No se permiten rentas donde la fecha de finalización sea menor o igual a la de inicio.
- **Precio Dinámico Automatizado:** El `total_price` no lo envía el cliente; el backend calcula la duración en segundos, la convierte a horas y la multiplica por la `tarifa_por_hora` de la bicicleta elegida.
- **Filtro de Listado:** El endpoint de lectura masiva permite búsquedas específicas mediante el parámetro opcional `?status=...`.

## Persistencia y migraciones
Alembic está configurado dinámicamente mediante la inyección del metadata corporativo (target_metadata = Base.metadata) dentro de alembic/env.py.

Versiones de esquema registradas en el historial:

`4e11cacc3578_initial_bikes_migration.py` mapea y genera la tabla estructural de `bikes`.

`7c961f4e1d0b_crear_tabla_users.py` mapea, genera la tabla estructural de `users` e implementa las restricciones únicas de índices.

`d98d735bfb97_crear_tabla_rentals.py` crea `rentals` junto con las restricciones de Llaves Foráneas.

## Ejecución en contenedores
`Dockerfile` :

- Construido sobre la imagen base oficial `python:3.11-slim`.

- Instala las dependencias del archivo requirements.txt (incluyendo email-validator).

- Mapea el volumen de código local directamente al directorio interno /code.

- Expone y ejecuta el servidor `Uvicorn` en el puerto 8000.

`docker-compose.yml`:

Servicio web: Contenedor de la aplicación FastAPI en modo desarrollo con la bandera --reload activa.

Servicio db: Motor de base de datos relacional PostgreSQL.

Mapeo de puertos locales (8000 para la API, 5434 mapeado externamente para aislamiento de ambiente local).

Comunicación interna resuelta a través de la red nativa de Docker mediante el host virtual @db:5432.

## Variables de entorno observadas en el código
El sistema centraliza y consume las siguientes configuraciones desde el archivo .env:

- `DATABASE_URL` (URL de conexión transaccional interna para Docker)
- `POSTGRES_USER` (Usuario administrador de la base de datos)
- `POSTGRES_PASSWORD` (Credencial de acceso segura para PostgreSQL)
- `POSTGRES_DB` (Nombre asignado a la base de datos de producción/desarrollo)

## Alcance actual
El proyecto cubre exitosamente el núcleo del catálogo operativo (Bicicletas) y el catálogo de clientes identificables (Usuarios), interactuando de forma persistente con un ambiente aislado en Docker. No incorpora aún mecanismos de autenticación (JWT), roles de seguridad, módulo de lógica transaccional de rentas, ni pipelines de integración continua.