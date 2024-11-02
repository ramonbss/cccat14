from src.application.repository.RideRepository import RideRepository
from src.application.repository.AccountRepository import AccountRepository


class StartRide:

    def __init__(
        self, ride_repository: RideRepository, account_dao: AccountRepository
    ) -> None:
        self.ride_repository = ride_repository
        self.account_dao = account_dao

    async def execute(self, input):
        ride = await self.ride_repository.get_ride(input["ride_id"])
        ride.status = "in_progress"
        await self.ride_repository.update(ride)
