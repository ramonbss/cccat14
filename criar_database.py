import aiosqlite
from src.conf.paths import DATABASE_FOLDER
import asyncio


async def create_databases():
    await create_users_db()
    await create_rides_db()
    await create_position_table()


async def create_users_db():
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


async def create_rides_db():
    async with aiosqlite.connect(f"{DATABASE_FOLDER}/app.db") as db:
        await db.execute(
            """
            CREATE TABLE IF NOT EXISTS cccat14_ride (
                ride_id TEXT PRIMARY KEY,
                passenger_id TEXT NOT NULL,
                driver_id TEXT,
                fare NUMERIC,
                distance NUMERIC,
                status TEXT,
                from_lat NUMERIC,
                from_long NUMERIC,
                to_lat NUMERIC,
                to_long NUMERIC,
                date TIMESTAMP
            )
        """
        )
        await db.commit()


async def create_position_table():
    async with aiosqlite.connect(f"{DATABASE_FOLDER}/app.db") as db:
        await db.execute(
            """
            CREATE TABLE IF NOT EXISTS cccat14_position(
                position_id UUID PRIMARY KEY,
                ride_id UUID,
                lat NUMERIC,
                long NUMERIC,
                date  TIMESTAMP
            )
"""
        )
        await db.commit()


asyncio.run(create_databases())
