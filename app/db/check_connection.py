import asyncio

from sqlalchemy import text
from app.db.session import engine


async def check_database_connection():
    try:
        async with engine.connect() as connection:
            result = await connection.execute(text("SELECT 1"))

            print("Database connection successful!")
            print(f"Test query result: {result.scalar()}")

    except Exception as e:
        print(f"Database connection failed: {e}")

    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(check_database_connection())