from fastapi import APIRouter,HTTPException, Depends,status
from ..schemas.register import Register, RegisterResponse
from ..services.users import create_user as create_user_
from ..database.database import get_db,AsyncSession
from typing import Annotated
import logging

router = APIRouter()

logger = logging.getLogger(__name__)

@router.post('/register', status_code=status.HTTP_201_CREATED, response_model=RegisterResponse)
async def register(payload : Register, db:AsyncSession =  Depends(get_db)):
    try:
        response = await create_user_(payload, db)
        return response

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )

    except Exception:
        logger.exception("Unexpected error while registering user")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while registering the user."
        )
