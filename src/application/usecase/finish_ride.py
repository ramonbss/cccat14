from src.application.repository.PositionRepository import PositionRepository
from src.application.repository.RideRepository import RideRepository
from src.domain.Position import Position
from src.domain.Ride import Ride
from src.domain.distance_calculator import DistanceCalculator


class FinishRide:

    def __init__(
        self, ride_repository: RideRepository, position_repository: PositionRepository
    ) -> None:
        self.ride_repository = ride_repository
        self.position_repository = position_repository

    async def execute(self, input):
        ride: Ride = await self.ride_repository.get_ride(input["ride_id"])
        if not ride:
            raise Exception("Ride not found")
        if ride.get_status() != "in_progress":
            raise Exception("To finish a ride, the ride must be in progress")

        positions = await self.position_repository.list_by_ride_id(ride.ride_id)
        total_distance = (
            DistanceCalculator.calculate_total_distance(positions) if positions else 0
        )
        ride.finish(total_distance)

        await self.ride_repository.update(ride)
