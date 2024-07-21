from src.application.repository.RideRepository import RideRepository
from src.application.repository.AccountRepository import AccountRepository


class StartRide:

    def __init__(
        self, ride_dao: RideRepository, account_dao: AccountRepository
    ) -> None:
        self.ride_dao = ride_dao
        self.account_dao = account_dao

    async def execute(self, input):
        ride = await self.ride_dao.get_ride(input["ride_id"])
        ride.status = "in_progress"
        await self.ride_dao.update(ride)
