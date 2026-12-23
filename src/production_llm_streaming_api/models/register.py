from fastapi import FastAPI
from ..database.database import Base
from sqlalchemy import Column, Integer, String, VARCHAR
from sqlalchemy.orm import Mapped, mapped_column

class UserRegister(Base):
    __tablename__="users"
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )
    email:Mapped[str] = mapped_column(
        String(50),
        nullable=False

    )
    password: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )




