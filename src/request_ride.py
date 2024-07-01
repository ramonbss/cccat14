import uuid
from datetime import datetime
from src.RideDAO import RideDAO


class RequestRide:

    def __init__(self, ride_dao: RideDAO) -> None:
        self.ride_dao = ride_dao

    async def execute(self, ride_infos):
        ride_infos["ride_id"] = str(uuid.uuid4())
        ride_infos["date"] = (datetime.strftime(datetime.today(), "%Y-%m-%d"),)

        await self.ride_dao.save(ride_infos)
        return {"ride_id": ride_infos["ride_id"]}
