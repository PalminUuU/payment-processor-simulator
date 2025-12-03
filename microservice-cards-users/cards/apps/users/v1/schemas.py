from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class UserCreateRequest(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=100)
    correo: EmailStr = Field(...)
    telefono: str = Field(..., min_length=7, max_length=15)
    contrasena: str = Field(..., min_length=6, max_length=100, alias="password")

class UserUpdateRequest(BaseModel):
    nombre: Optional[str] = Field(None, max_length=100)
    correo: Optional[EmailStr] = Field(None)
    telefono: Optional[str] = Field(None, max_length=15)
    contrasena: Optional[str] = Field(None, max_length=100)

class UserResponse(BaseModel):
    id: str = Field(..., alias="_id")
    nombre: str
    correo: EmailStr