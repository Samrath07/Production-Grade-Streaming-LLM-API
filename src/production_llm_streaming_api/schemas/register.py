from pydantic import BaseModel, EmailStr, field_validator


class Register(BaseModel):
    email: EmailStr
    password: str

    @field_validator("password")
    @classmethod
    def password_must_not_be_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Password must not be empty or whitespace only")
        if len(value) <= 8:
            raise ValueError("Password must be at least 8 characters long")
        return value

class RegisterResponse(BaseModel):
    message: str
    user_id:int
    email:str
