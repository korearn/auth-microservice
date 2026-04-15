from fastapi import FastAPI
from app.routers import register, login, me
from app.models.base import Base
from app.core.database import engine

# Creamos las tablas
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Auth Microservice API")

# Como las rutas en los routers ya tienen el "/nombre", aquí no ponemos prefix
# 'tags' para organizar el Swagger
app.include_router(register.router, tags=["Authentication"])
app.include_router(login.router, tags=["Authentication"])
app.include_router(me.router, tags=["Users"])