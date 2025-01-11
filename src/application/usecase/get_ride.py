import uuid
import re
from src.domain.Position import Position

from src.application.repository.RideRepository import RideRepository
from src.application.repository.PositionRepository import PositionRepository
from math import radians, cos, sin, asin, sqrt
from src.domain.distance_calculator import DistanceCalculator


class GetRide:

    def __init__(
        self, ride_repository: RideRepository, position_repository: PositionRepository
    ) -> None:
        self.ride_repository = ride_repository
        self.position_repository = position_repository

    async def execute(self, ride_id: str):
        get_ride_output = await self.ride_repository.get_ride(ride_id)
        if get_ride_output is None:
            raise ValueError("Ride not found")
        positions = await self.position_repository.list_by_ride_id(ride_id)
        print(f"Positionexc: {positions}")
        total_distance = (
            DistanceCalculator.calculate_total_distance(positions) if positions else 0
        )
        print(f"total distancx: {total_distance}")

        print(f"\ngetride res: {get_ride_output.fare}\n")

        return {
            "ride_id": get_ride_output.ride_id,
            "status": get_ride_output.get_status(),
            "driver_id": get_ride_output.get_driver_id(),
            "passenger_id": get_ride_output.passenger_id,
            "distance": total_distance,
            "fare": get_ride_output.fare,
        }
