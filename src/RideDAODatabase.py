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

    def to_dict(self, database_output):
        return (
            {
                "ride_id": database_output[0],
                "passenger_id": database_output[1],
                "driver_id": database_output[2],
                "fare": database_output[3],
                "distance": database_output[4],
                "status": database_output[5],
                "from_lat": database_output[6],
                "from_long": database_output[7],
                "to_lat": database_output[8],
                "to_long": database_output[9],
                "date": database_output[10],
            }
            if database_output
            else None
        )

    async def get_ride(self, ride_id: str):
        database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
        try:
            async with database_connection.execute(
                "SELECT * FROM cccat14_ride WHERE ride_id = ?", (ride_id,)
            ) as cursor:
                return self.to_dict(await cursor.fetchone())
        finally:
            await database_connection.close()

    async def get_ride_by_passenger_id(self, passenger_id: str):
        database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
        try:
            async with database_connection.execute(
                "SELECT * FROM cccat14_ride WHERE passenger_id = ?", (passenger_id,)
            ) as cursor:
                return self.to_dict(await cursor.fetchone())
        finally:
            await database_connection.close()

    async def update(self, ride_infos):
        database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
        update_query = f"UPDATE cccat14_ride SET status = {ride_infos["status"]}, driver_id = {ride_infos["driver_id"]} WHERE ride_id = {ride_infos["ride_id"]}"
        print(f"Update query: {update_query}")
        try:
            async with database_connection.execute(
                "UPDATE cccat14_ride SET status = ?, driver_id = ? WHERE ride_id = ?",
                (
                    ride_infos["status"],
                    ride_infos["driver_id"],
                    ride_infos["ride_id"],
                ),
            ):
                await database_connection.commit()
        finally:
            await database_connection.close()
