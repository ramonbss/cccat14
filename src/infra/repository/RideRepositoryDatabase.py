from datetime import datetime
from typing import Optional
from src.domain.Ride import Ride
from src.conf.paths import DATABASE_FOLDER
import aiosqlite
from src.application.repository.RideRepository import RideRepository


class RideRepositoryDatabase(RideRepository):
    def __init__(self) -> None: ...

    async def save(self, ride_infos: Ride):
        database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
        try:
            await database_connection.execute(
                "INSERT INTO cccat14_ride (ride_id, passenger_id, status, from_lat, from_long, to_lat, to_long, date) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    ride_infos.ride_id,
                    ride_infos.passenger_id,
                    ride_infos._status.value,
                    ride_infos.from_lat,
                    ride_infos.from_long,
                    ride_infos.to_lat,
                    ride_infos.to_long,
                    ride_infos.date,
                ),
            )
            await database_connection.commit()
        finally:
            await database_connection.close()

    def to_ride(self, database_output) -> Ride:
        # Convert a row from the database into Ride object
        ride_dict = {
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
            "date": datetime.strptime(database_output[10], "%Y-%m-%d"),
        }
        return Ride(**ride_dict)

    async def get_ride(self, ride_id: str) -> Optional[Ride]:
        database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
        try:
            async with database_connection.execute(
                "SELECT * FROM cccat14_ride WHERE ride_id = ?", (ride_id,)
            ) as cursor:

                cursor_output = await cursor.fetchone()
                if not cursor_output:
                    return None
                return self.to_ride(cursor_output)
        finally:
            await database_connection.close()

    async def get_active_ride_by_passenger_id(
        self, passenger_id: str
    ) -> Optional[Ride]:
        database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
        try:
            async with database_connection.execute(
                "SELECT * FROM cccat14_ride WHERE passenger_id = ?", (passenger_id,)
            ) as cursor:
                cursor_output = await cursor.fetchone()
                if not cursor_output:
                    return None
                return self.to_ride(cursor_output)
        finally:
            await database_connection.close()

    async def update(self, ride_infos: Ride):
        database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
        update_query = f"UPDATE cccat14_ride SET status = {ride_infos._status}, driver_id = {ride_infos.driver_id}, distance = {ride_infos.distance}, fare = {ride_infos.fare} WHERE ride_id = {ride_infos.ride_id}"
        print(f"Update query: {update_query}")
        try:
            async with database_connection.execute(
                "UPDATE cccat14_ride SET status = ?, driver_id = ?, distance = ?, fare = ? WHERE ride_id = ?",
                (
                    ride_infos._status.value,
                    ride_infos.driver_id,
                    ride_infos.distance,
                    ride_infos.fare,
                    ride_infos.ride_id,
                ),
            ):
                await database_connection.commit()
        finally:
            await database_connection.close()
