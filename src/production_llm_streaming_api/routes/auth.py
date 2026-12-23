# from fastapi import APIRouter,HTTPException, Depends
# from ..schemas.register import Register
# from ..services.auth import create_user
# from ..database.database import get_db,AsyncSession
# from typing import Annotated

# router = APIRouter()

# @router.post('/register', status_code=200)
# async def register(payload : Register):
#     try:
#         response = await create_user(payload)
#         return response
#     except Exception as e:
#         raise HTTPException(status_code=403, detail=f"Error occurred while creating user: {e}.")
        
