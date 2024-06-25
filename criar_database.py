import aiosqlite
from src.conf.paths import DATABASE_FOLDER
import asyncio


async def create_db():
    async with aiosqlite.connect(f"{DATABASE_FOLDER}/app.db") as db:
        await db.execute(
            """
            CREATE TABLE IF NOT EXISTS cccat14_account (
                account_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                cpf TEXT NOT NULL,
                car_plate TEXT,
                is_passenger BOOL DEFAULT False,
                is_driver BOOL DEFAULT False
            )
        """
        )
        await db.commit()


asyncio.run(create_db())
