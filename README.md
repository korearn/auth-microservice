# FastAPI Auth Microservice 🔐

Microservicio de autenticación robusto construido con **FastAPI**, **SQLAlchemy 2.0** y **JWT (JSON Web Tokens)**. Este proyecto implementa el flujo completo de registro, login y protección de rutas bajo estándares de la industria.

## 🚀 Características
- **Arquitectura Limpia**: Separación lógica en modelos, esquemas, routers y dependencias.
- **Seguridad JWT**: Generación y validación de tokens de acceso asíncronos.
- **Hashing de Contraseñas**: Implementación de `passlib` con el algoritmo `bcrypt`.
- **Inyección de Dependencias**: Gestión eficiente de sesiones de base de datos y validación de usuario actual.
- **Documentación Automática**: Integración nativa con Swagger UI para pruebas de endpoints.

## 🛠️ Tecnologías
- **Backend**: FastAPI
- **Base de Datos**: SQLite con SQLAlchemy 2.0 (ORM)
- **Validación**: Pydantic v2
- **Seguridad**: PyJWT & Passlib

## 📁 Estructura del Proyecto
```text
app/
├── core/       # Configuración de seguridad y base de datos
├── models/     # Modelos de SQLAlchemy
├── schemas/    # Modelos de Pydantic (Validación)
├── routers/    # Endpoints de la API
└── main.py     # Punto de entrada
```

## ⚙️ Instalación

    Clonar el repositorio.

    Crear entorno virtual: python -m venv .venv.

    Activar entorno: source .venv/bin/activate.

    Instalar dependencias: pip install -r requirements.txt.

    Ejecutar servidor: uvicorn app.main:app --reload.

## 🧪 Pruebas

Accede a http://localhost:8000/docs para interactuar con la API mediante la interfaz de Swagger.