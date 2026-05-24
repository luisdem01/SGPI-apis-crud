# SGPI - Backend API (FastAPI + SQLAlchemy)

Backend principal del **Sistema de Gestión de Proyectos de Investigación (SGPI)** de la UNMSM. Esta API está desarrollada en **Python 3.10+** utilizando **FastAPI** para alto rendimiento asíncrono y **SQLAlchemy 2.0** como ORM para la interacción con PostgreSQL (Supabase).

## Características Principales

*   **Arquitectura Asíncrona:** Utiliza `asyncpg` y `asyncio` para consultas concurrentes de alta velocidad.
*   **Búsqueda Global Paralela:** Endpoint `/api/v1/search` que ejecuta búsquedas transversales (5 tablas) concurrentemente vía `asyncio.gather`.
*   **Autenticación Integrada con Supabase:** Valida de manera local los tokens JWT emitidos por el módulo Auth de Supabase y extrae los metadatos de roles (Ej. `rol_sistema: "Administrador"`).
*   **Auditoría Inmutable Automática:** Cualquier evento de inserción o modificación en entidades CRUD detona automáticamente la inserción en la tabla `log_auditoria` sin depender de endpoints expuestos.
*   **Validación Estricta:** Uso intensivo de Pydantic para asegurar que la entrada/salida de datos cumpla con el DDL del SGPI.

## Requisitos

*   Python 3.10 o superior
*   Base de datos PostgreSQL (idealmente Supabase) instanciada con el script `SGPI-DDLS.sql`

## Instalación y Configuración

1.  **Clonar el repositorio y crear un entorno virtual:**
    ```bash
    python -m venv venv
    # En Windows:
    venv\Scripts\activate
    # En Linux/Mac:
    source venv/bin/activate
    ```

2.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configurar Variables de Entorno:**
    Duplica el archivo `.env.example` y renómbralo a `.env`.
    Completa los datos con las credenciales de tu proyecto Supabase:
    ```env
    DATABASE_URL=postgresql+asyncpg://postgres:TU_PASSWORD_REAL@TU_HOST:5432/postgres
    JWT_SECRET=tu_secreto_jwt_de_supabase
    ```

## Ejecución del Servidor de Desarrollo

Para correr la API localmente con recarga automática:

```bash
uvicorn app.main:app --reload
```

La documentación interactiva (Swagger UI) estará disponible automáticamente en:
**http://localhost:8000/docs**

## Estructura del Proyecto

*   `app/api/v1/`: Controladores (routers) agrupados por entidad.
*   `app/core/`: Componentes base del sistema (`config.py`, `security.py`, `audit.py`).
*   `app/crud/`: Lógica de acceso a base de datos usando el patrón Genérico de repositorio.
*   `app/db/`: Configuración y sesión del motor de SQLAlchemy.
*   `app/models/domain.py`: Mapeo explícito (Declarative Base) de las tablas SQL.
*   `app/schemas/domain_schemas.py`: Modelos Pydantic para parseo y validación JSON.
