import asyncio

from sqlalchemy import text
from app.core.database import engine


async def main():
    async with engine.connect() as connection:
        await connection.execute(text("SELECT 1"))
    print("Connexion PostgreSQL réussie !")


asyncio.run(main())
