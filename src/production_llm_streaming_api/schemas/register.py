from pydantic import BaseModel, EmailStr


class Register(BaseModel):
    email: EmailStr
    password: str

class RegisterResponse(BaseModel):
    id: int
    email:EmailStr
    password:str