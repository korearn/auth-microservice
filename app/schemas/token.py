from pydantic import BaseModel

class Token(BaseModel):
    access_token: str
    token_type: str # Requerido por el estándar OAuth2 de FastAPI

class TokenData(BaseModel):
    user_id: int | None = None