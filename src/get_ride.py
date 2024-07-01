import uuid
import re
from src.cpf_validator import validate_cpf

from src.RideDAO import RideDAO


class GetRide:

    def __init__(self, ride_dao: RideDAO) -> None:
        self.ride_dao = ride_dao

    async def execute(self, ride_id: str):
        get_ride_output = await self.ride_dao.get_ride(ride_id)
        return get_ride_output
