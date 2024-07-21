import uuid
import re
from src.domain.cpf_validator import validate_cpf

from src.application.repository.RideRepository import RideRepository


class GetRide:

    def __init__(self, ride_dao: RideRepository) -> None:
        self.ride_dao = ride_dao

    async def execute(self, ride_id: str):
        get_ride_output = await self.ride_dao.get_ride(ride_id)
        return get_ride_output
