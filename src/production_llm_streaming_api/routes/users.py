from fastapi import APIRouter,HTTPException, Depends,status
from ..schemas.register import Register, RegisterResponse
from ..services.users import create_user as create_user_, user_logIn
from ..database.database import get_db,AsyncSession
import logging
from ..schemas.login import LoginSchema, TokenResponse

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

    except Exception as e:
        logger.exception("Unexpected error while registering user")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.post('/login', status_code=status.HTTP_200_OK, response_model=TokenResponse)
async def user_authentication(payload:LoginSchema, db: AsyncSession = Depends(get_db)):
    try:
        response = await user_logIn(payload, db)
        return response 
    except HTTPException:
        raise
    except Exception:
        logger.exception("Error occurred while logging.")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error",
        )
