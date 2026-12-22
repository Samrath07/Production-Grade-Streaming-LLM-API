
import asyncio

from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine

from .config import settings
from .database.database import DATABASE_URL


async def check_connection():
    engine = create_async_engine(DATABASE_URL)
    print("DB User:", settings.postgres_user)
    print("DB Name:", settings.postgres_db)
    print("DB Host: 127.0.0.1")
    print("DB Port:", settings.postgres_port)

    try:
        async with engine.connect() as conn:
            result = await conn.execute(text("SELECT 1"))
            print("SUCCESS: Database connection established")
            print("Result:", result.scalar())

    except Exception as e:
        print("FAILED:", repr(e))

    finally:
        await engine.dispose()





if __name__ == "__main__":
    asyncio.run(check_connection())
