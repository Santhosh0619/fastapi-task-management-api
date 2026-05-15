from pydantic import BaseModel, EmailStr, Field
from enum import Enum

class Role(str, Enum):
    admin = "admin"
    user = "user"

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str=Field(min_length=6, max_length=20)
    role: Role=Field(default=Role.user)

class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: Role

    class Config:
        from_attributes=True

class UserLogin(BaseModel):
    email: EmailStr
    password: str=Field(min_length=6, max_length=20)

class Token(BaseModel):
    access_token: str
    token_type: str
