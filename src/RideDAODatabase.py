from src.conf.paths import DATABASE_FOLDER
import aiosqlite
from src.RideDAO import RideDAO


class RideDAODatabase(RideDAO):
    def __init__(self) -> None: ...

    async def save(self, ride_infos):
        database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
        try:
            await database_connection.execute(
                "INSERT INTO cccat14_ride (ride_id, passenger_id, driver_id, fare, distance, status, from_lat, from_long, to_lat, to_long, date) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    ride_infos["ride_id"],
                    ride_infos["passenger_id"],
                    ride_infos["driver_id"],
                    ride_infos["fare"],
                    ride_infos["distance"],
                    ride_infos["status"],
                    ride_infos["from_lat"],
                    ride_infos["from_long"],
                    ride_infos["to_lat"],
                    ride_infos["to_long"],
                    ride_infos["date"],
                ),
            )
            await database_connection.commit()
        finally:
            await database_connection.close()

    async def get_ride(self, ride_id: str):
        database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
        try:
            async with database_connection.execute(
                "SELECT * FROM cccat14_ride WHERE ride_id = ?", (ride_id,)
            ) as cursor:
                return await cursor.fetchone()
        finally:
            await database_connection.close()
