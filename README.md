# Price Monitor System - Docker Labs 🚀

Este es un laboratorio práctico de arquitectura de microservicios utilizando **Docker** y **Docker Compose**. El sistema simula un monitor de precios automatizado escrito en Python que extrae/genera información de forma continua y la almacena de manera persistente en una base de datos relacional, ofreciendo además una interfaz web de administración.

---

## 🛠️ Arquitectura del Sistema

El proyecto está compuesto por tres microservicios completamente contenedorizados que se comunican a través de una red privada interna de Docker:

* **`mi-script-monitor` (Python 3.11-slim):** Script personalizado que simula el monitoreo de un producto ("Suscripción Premium"), manejando resiliencia en la conexión mediante reintentos automáticos si la base de datos no está lista de inmediato.
* **`mi-postgres` (PostgreSQL 15-alpine):** Motor de base de datos relacional encargado del almacenamiento persistente del historial de precios utilizando volúmenes de Docker.
* **`mi-administrador` (Adminer):** Interfaz gráfica web ligera que permite conectarse a PostgreSQL para auditar, consultar y gestionar las tablas de forma visual.

---

## 🚀 Requisitos Previos

Antes de arrancar, asegúrate de tener instalado en tu máquina:

* [Docker Desktop](https://www.docker.com/products/docker-desktop/) (v20.10+ o superior)
* [Docker Compose V2](https://docs.docker.com/compose/)

---

## 📦 Instalación y Despliegue

Para clonar y ejecutar el entorno localmente:

Levantar la infraestructura:
Ejecuta el siguiente comando para construir la imagen personalizada de Python e iniciar todos los servicios en segundo plano (detached mode):

Bash
docker-compose up -d --build
Verificar el funcionamiento (Logs):
Puedes espiar el comportamiento del monitor de precios en tiempo real ejecutando:

Bash
docker-compose logs -f mi-script-monitor
Deberías observar el mensaje de conexión exitosa y el guardado de precios cada 10 segundos.

📊 Verificación de Datos en el Navegador
Una vez que los contenedores estén activos, puedes validar la persistencia de los datos de forma visual:

Abre tu navegador e ingresa a: http://localhost:8080

Completa el formulario de inicio de sesión de Adminer con las siguientes credenciales:

Sistema: PostgreSQL

Servidor: mi-postgres

Usuario: postgres

Contraseña: mi_secreto

Base de datos: postgres

Selecciona la tabla historial_precios y haz clic en "Select data" para auditar los registros generados por el contenedor de Python.

🧹 Limpieza del Entorno
Si deseas detener el laboratorio y limpiar los contenedores intermedios creados, ejecuta:

Bash
docker-compose down --remove-orphans
Desarrollado como parte de prácticas profesionales en Infraestructura como Contenedores (IaC) y DevOps.