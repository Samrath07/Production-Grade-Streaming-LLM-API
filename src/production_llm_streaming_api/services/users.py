from sqlalchemy.ext.asyncio import AsyncSession

from ..schemas.register import Register as RegisterSchema
from ..models.register import UserRegister


async def create_user(payload: RegisterSchema, db: AsyncSession):

    try:
        user = UserRegister(
            email=payload.email,
            password=payload.password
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