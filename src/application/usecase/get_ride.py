import uuid
import re
from src.domain.Position import Position
from src.domain.cpf_validator import validate_cpf

from src.application.repository.RideRepository import RideRepository
from src.application.repository.PositionRepository import PositionRepository
from math import radians, cos, sin, asin, sqrt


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
        total_distance = self.calculate_total_distance(positions) if positions else 0

        return {
            "ride_id": get_ride_output.ride_id,
            "status": get_ride_output.get_status(),
            "driver_id": get_ride_output.get_driver_id(),
            "passenger_id": get_ride_output.passenger_id,
            "distance": total_distance,
        }

    def calculate_total_distance(self, positions: list[Position]):
        total_distance = 0.0

        print(f"Positions: {positions}")

        for i in range(1, len(positions)):
            lat1, lon1 = positions[i - 1].lat, positions[i - 1].long
            lat2, lon2 = positions[i].lat, positions[i].long
            total_distance += self.haversine(lat1, lon1, lat2, lon2)

        return round(total_distance)

    def haversine(self, lat1, lon1, lat2, lon2):
        # Convert latitude and longitude from degrees to radians
        lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])

        # Haversine formula
        dlon = lon2 - lon1
        dlat = lat2 - lat1
        a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
        c = 2 * asin(sqrt(a))
        r = 6371  # Radius of Earth in kilometers
        return c * r
