from src.RideDAO import RideDAO
from src.AccountDAO import AccountDAO


class AcceptRide:

    def __init__(self, ride_dao: RideDAO, account_dao: AccountDAO) -> None:
        self.ride_dao = ride_dao
        self.account_dao = account_dao

    async def execute(self, input):
        ride = await self.ride_dao.get_ride(input["ride_id"])

        ride["status"] = "accepted"
        ride["driver_id"] = input["driver_id"]

        await self.ride_dao.update(ride)
