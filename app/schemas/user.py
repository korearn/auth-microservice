from pydantic import BaseModel, Field, EmailStr, ConfigDict

class UserBase(BaseModel):
    email: str # Si se instala 'email-validator', se puede usar EmailStr

class UserCreate(UserBase):
    password: str = Field(..., min_length=8)

class UserResponse(UserBase):
    id: int
    is_active: bool

    # Permite a Pydantic leer el modelo de SQLAlchemy
    model_config = ConfigDict(from_attributes=True)