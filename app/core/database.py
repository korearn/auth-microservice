from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Usamos SQLite (check_same_thread=False es necesario en FastAPI para SQLite)
DATABASE_URL = "sqlite:///./auth_db.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# SessionLocal va FUERA de la función para no recrear la fábrica de sesiones
SessionLocal = sessionmaker(autocommit=False, autoflush=False, engine=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()