from uuid import uuid4
from datetime import datetime


class Position:
    def __init__(
        self, position_id: str, ride_id: str, lat: float, long: float, date: datetime
    ):
        self.position_id = position_id
        self.ride_id = ride_id
        self.lat = lat
        self.long = long
        self.date = date

    @staticmethod
    def create(ride_id: str, lat: float, long: float):
        position_id = str(uuid4())
        date = datetime.now()
        return Position(position_id, ride_id, lat, long, date)
