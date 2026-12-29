from pydantic import BaseModel, EmailStr


class LoginSchema(BaseModel):
    email:str
    password:str


class TokenResponse(BaseModel):
    email:EmailStr
    access_token : str
    token_type : str = 'bearer'
