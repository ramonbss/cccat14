from src.application.repository.PositionRepository import PositionRepository
from src.application.repository.RideRepository import RideRepository
from src.application.repository.AccountRepository import AccountRepository
from src.domain.Position import Position
from src.domain.Ride import Ride


class UpdatePosition:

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
            raise Exception("To update position ride must be in progress")
        position = Position.create(input["ride_id"], input["lat"], input["long"])
        await self.position_repository.save(position)
