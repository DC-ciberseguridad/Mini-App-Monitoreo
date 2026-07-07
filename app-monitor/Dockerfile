# 1. Usar una imagen oficial de Python ligera como base
FROM python:3.11-slim

# 2. Definir la carpeta de trabajo dentro del contenedor
WORKDIR /app

# 3. Instalar la librería de Postgres para Python
RUN pip install psycopg2-binary

# 4. Copiar nuestro script de la computadora al contenedor
COPY monitor.py .

# 5. El comando que se ejecutará cuando el contenedor arranque
CMD ["python", "-u", "monitor.py"]