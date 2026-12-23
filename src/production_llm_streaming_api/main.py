from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from .database.database import Base, engine, get_db
from .routes import users


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()


app = FastAPI(lifespan=lifespan)

app.include_router(users.router)

# @app.get("/health/db")
# async def db_healthcheck(db: DbSession):
#     result = await db.execute(text("SELECT 1"))
    
#     return {"status": "connected", "result": result.scalar()}


# @app.get("/items")
# async def list_items(db: DbSession):
#     result = await db.execute(select(Item))
#     return result.scalars().all()