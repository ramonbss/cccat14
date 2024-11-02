from src.application.repository.RideRepository import RideRepository
from src.application.repository.AccountRepository import AccountRepository


class AcceptRide:

    def __init__(
        self, ride_repository: RideRepository, account_dao: AccountRepository
    ) -> None:
        self.ride_repository = ride_repository
        self.account_dao = account_dao

    async def execute(self, input):
        account = await self.account_dao.get_by_account_id(input["driver_id"])
        if not account.is_driver:
            raise ValueError("Only drivers can accept a ride")
        ride = await self.ride_repository.get_ride(input["ride_id"])

        ride.status = "accepted"
        ride.driver_id = input["driver_id"]

        await self.ride_repository.update(ride)
