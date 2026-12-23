from pydantic import BaseModel, EmailStr


class Register(BaseModel):
    email: EmailStr
    password: str

class RegisterResponse(BaseModel):
    message: str
    user_id:int
    email:str