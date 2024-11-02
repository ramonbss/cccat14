from typing import Awaitable
from src.application.repository.PositionRepository import PositionRepository
from src.domain.Position import Position
from src.infra.database.database_connection import DatabaseConnection


class PositionRepositoryDatabase(PositionRepository):
    def __init__(self, connection: DatabaseConnection) -> None:
        self.connection = connection

    async def save(self, position: Position) -> Awaitable:
        await self.connection.query(
            "INSERT INTO cccat14_position (position_id, ride_id, lat, long, date) VALUES (?,?,?,?,?)",
            (
                position.position_id,
                position.ride_id,
                position.lat,
                position.long,
                position.date,
            ),
        )

    async def list_by_ride_id(self, ride_id: str) -> Awaitable[list[Position]]:
        positions_data = await self.connection.query_all(
            f"SELECT * FROM cccat14_position where ride_id = ? ORDER BY  date",
            (ride_id,),
        )
        if positions_data is None:
            return
        positions: list[Position] = []
        for position_data in positions_data:
            positions.append(
                Position(
                    position_data["position_id"],
                    position_data["ride_id"],
                    position_data["lat"],
                    position_data["long"],
                    position_data["date"],
                )
            )
        return positions
