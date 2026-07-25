# Usa una imagen oficial de Python ligera
FROM python:3.11-slim

# Evita que Python escriba archivos .pyc en el contenedor
ENV PYTHONDONTWRITEBYTECODE=1
# Evita que Python guarde en buffer las salidas (muestra los prints en consola al instante)
ENV PYTHONUNBUFFERED=1

# Establece el directorio de trabajo dentro del contenedor
WORKDIR /code

# Copia primero el archivo de requerimientos para aprovechar la caché de Docker
COPY ./requirements.txt /code/requirements.txt

# Instala las dependencias de Python
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Copia todo el código de nuestra carpeta local al contenedor
COPY . /code/

# Expone el puerto 8000 que es donde escuchará FastAPI
EXPOSE 8000

COPY ./app /code/app

# Comando por defecto para arrancar la app con recarga en vivo (hot-reload)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]