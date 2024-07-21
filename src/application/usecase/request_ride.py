import uuid
from datetime import datetime
from src.domain.Ride import Ride
from src.application.repository.RideRepository import RideRepository
from src.application.repository.AccountRepository import AccountRepository
from src.domain.Account import Account


class RequestRide:

    def __init__(
        self, ride_dao: RideRepository, account_dao: AccountRepository
    ) -> None:
        self.ride_dao = ride_dao
        self.account_dao = account_dao

    async def execute(self, ride_infos):
        account: Account = await self.account_dao.get_by_account_id(
            ride_infos["passenger_id"]
        )
        print(f"account data: {account}")
        if not account:
            raise ValueError("Account does not exists")
        if account.is_passenger == False:
            raise ValueError("Only passengers can request a ride")

        if await self.ride_dao.get_active_ride_by_passenger_id(
            ride_infos["passenger_id"]
        ):
            raise ValueError("Passenger has an active ride")

        ride = Ride.create(
            ride_infos["passenger_id"],
            ride_infos["from_lat"],
            ride_infos["from_long"],
            ride_infos["to_long"],
            ride_infos["to_lat"],
        )

        await self.ride_dao.save(ride)
        return {"ride_id": ride.ride_id}
