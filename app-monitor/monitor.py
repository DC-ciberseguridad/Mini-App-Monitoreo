import os
import time
import random
import psycopg2  # Biblioteca para conectar con PostgreSQL

# 1. Leer las credenciales desde las Variables de Entorno (¡Como lo aprendiste en el Lab 1!)
DB_HOST = os.getenv("DB_HOST", "mi-postgres")
DB_NAME = os.getenv("DB_NAME", "postgres")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASS = os.getenv("POSTGRES_PASSWORD", "mi_secreto")

print("🤖 Iniciando el script de monitoreo...")

# 2. Conectar a la base de datos con reintentos automáticos
conn = None  # ¡Asegúrate de que esta línea esté aquí!
while not conn:
    try:
        print("⏳ Intentando conectar a la base de datos...")
        conn = psycopg2.connect(host=DB_HOST, database=DB_NAME, user=DB_USER, password=DB_PASS)
    except psycopg2.OperationalError:
        print("❌ La base de datos aún no está lista. Reintentando en 3 segundos...")
        time.sleep(3)

cursor = conn.cursor()
print("🚀 ¡Conexión establecida con éxito!")

# 3. Crear una tabla si no existe
cursor.execute("""
    CREATE TABLE IF NOT EXISTS historial_precios (
        id SERIAL PRIMARY KEY,
        fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        producto VARCHAR(50),
        precio NUMERIC
    );
""")
conn.commit()

# 4. Simular el monitoreo: Registrar un precio aleatorio cada 10 segundos
try:
    while True:
        precio_simulado = round(random.uniform(90.0, 110.0), 2)
        cursor.execute(
            "INSERT INTO historial_precios (producto, precio) VALUES (%s, %s);",
            ("Suscripción Premium", precio_simulado)
        )
        conn.commit()
        print(f"✅ Precio monitoreado y guardado: ${precio_simulado}")
        time.sleep(10)
except KeyboardInterrupt:
    print("👋 Monitoreo detenido.")
finally:
    cursor.close()
    conn.close()