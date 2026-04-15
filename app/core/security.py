import jwt
from passlib.context import CryptContext
from typing import Dict

# Clave estática para desarrollo (en producción va en el .env)
SECRET_KEY = "super-secret-key-para-desarrollo"
ALGORITHM = "HS256"

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: Dict) -> str:
    # Usamos PyJWT para codificar
    encoded_jwt = jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt