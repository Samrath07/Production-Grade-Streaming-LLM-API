from sqlalchemy.ext.asyncio import AsyncSession

from ..schemas.register import Register as RegisterSchema
from ..models.register import UserRegister
from datetime import UTC, datetime, timedelta
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jwt.exceptions import InvalidTokenError
from pwdlib import PasswordHash
from pydantic import BaseModel

password_hash = PasswordHash.recommended()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def hash_password(plain_password: str) -> str:
    return password_hash.hash(plain_password)

def verify_password(plain_password:str,hashed_password:str) -> bool:
    return password_hash.verify(plain_password,hashed_password)


async def create_user(payload: RegisterSchema, db: AsyncSession):

    try:
        hashed_password = hash_password(payload.password)
        user = UserRegister(
            email=payload.email,
            password=hashed_password
        )

        db.add(user)

        await db.commit()
        await db.refresh(user)

        return {
            "message": "User registered successfully.",
            "user_id": user.id,
            "email": user.email
        }

    except Exception:
        await db.rollback()
        raise