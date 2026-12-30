from fastapi import FastAPI
from ..database.database import Base
from sqlalchemy import Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

class User(Base):
    __tablename__ = "users"
    __table_args__ = (UniqueConstraint("email", name="uq_users_email"),)
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )
    email:Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )
    password: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )




