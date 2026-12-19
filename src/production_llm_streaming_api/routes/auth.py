from fastapi import APIRouter
from ..schemas.register import Register

router = APIRouter(tags="users")

@router.post('/register')
async def register(payload : Register):

    response = await create_user(payload)
    return response
