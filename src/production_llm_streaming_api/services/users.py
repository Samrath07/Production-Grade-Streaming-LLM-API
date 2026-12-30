from sqlalchemy.ext.asyncio import AsyncSession
from ..schemas.register import Register as RegisterSchema
from ..models.register import User
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash
import jwt
from datetime import datetime, timedelta, timezone
import os
from dotenv import load_dotenv
from ..schemas.login import LoginSchema
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status

load_dotenv()
password_hash = PasswordHash.recommended()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")
ACCESS_TOKEN_EXPIRE_MINUTES = os.getenv('ACCESS_TOKEN_EXPIRE_MINUTES')
ALGORITHM = os.getenv('ALGORITHM')
SECRET_KEY = os.getenv('JWT_SECRET')



def hash_password(plain_password: str) -> str:
    return password_hash.hash(plain_password)

def verify_password(plain_password:str,hashed_password:str) -> bool:
    return password_hash.verify(plain_password,hashed_password)

def create_access_token(subject: str, secret_key: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=float(ACCESS_TOKEN_EXPIRE_MINUTES))  #
    payload = {"sub": subject, "exp": expire}  
    return jwt.encode(payload, secret_key, algorithm=ALGORITHM)

async def create_user(payload: RegisterSchema, db: AsyncSession):

    try:
        email = payload.email.strip().lower()
        exists = await db.execute(select(User).where(User.email == email))
        if exists.scalar_one_or_none():
            raise ValueError("Email already registered")
        hashed_password = hash_password(payload.password)
        user = User(
            email=email,
            password=hashed_password
        )

        db.add(user)

        await db.commit()
        # await db.refresh(user)

        return {
            "message": "User registered successfully.",
            "user_id": user.id,
            "email": user.email
        }

    except IntegrityError as e:
        await db.rollback()
        constraint_name = getattr(e.orig, "constraint_name", None)
        if constraint_name is None:
            constraint_name = getattr(
                getattr(e.orig, "diag", None), "constraint_name", None
            )
        if constraint_name == "uq_users_email":
            raise ValueError("Email already registered") from e
        raise
    except Exception:
        await db.rollback()
        raise


async def user_logIn(payload : LoginSchema, db: AsyncSession):
    try:
        email = payload.email.strip().lower()
        user = (await db.execute(select(User).where(User.email == email))).scalar_one_or_none()

        if not user or not verify_password(payload.password,user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email! ",
                headers={"WWW-Authenticate": "Bearer"}
            )
        return {"access_token": create_access_token(user.id,SECRET_KEY), "email": email}
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=e)

    
    
