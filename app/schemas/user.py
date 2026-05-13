from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str=Field(min_length=6, max_length=20)

class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        from_attributes=True

class UserLogin(BaseModel):
    email: EmailStr
    password: str=Field(min_length=6, max_length=20)

class Token(BaseModel):
    access_token: str
    token_type: str
