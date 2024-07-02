import uuid
from datetime import datetime
from src.RideDAO import RideDAO
from src.AccountDAO import AccountDAO


class RequestRide:

    def __init__(self, ride_dao: RideDAO, account_dao: AccountDAO) -> None:
        self.ride_dao = ride_dao
        self.account_dao = account_dao

    async def execute(self, ride_infos):
        account = await self.account_dao.get_by_account_id(ride_infos["passenger_id"])
        print(f"account data: {account}")
        if not account:
            raise ValueError("Account does not exists")
        if account[5] == False:
            raise ValueError("Only passengers can request a ride")

        if await self.ride_dao.get_ride_by_passenger_id(ride_infos["passenger_id"]):
            raise ValueError("Passenger has an active ride")

        ride_infos["ride_id"] = str(uuid.uuid4())
        ride_infos["date"] = datetime.strftime(datetime.today(), "%Y-%m-%d")
        ride_infos["status"] = "requested"

        await self.ride_dao.save(ride_infos)
        return {"ride_id": ride_infos["ride_id"]}
