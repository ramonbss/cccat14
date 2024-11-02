from datetime import datetime
from typing import Optional
from uuid import uuid4


class Ride:

    def __init__(
        self,
        ride_id: str,
        passenger_id: str,
        driver_id: str,
        status: str,
        date: datetime,
        from_lat: float,
        from_long: float,
        to_lat: float,
        to_long: float,
        fare: float,
        distance: float,
    ) -> None:
        self.ride_id = ride_id
        self.passenger_id = passenger_id
        self.driver_id = driver_id
        self.status = status
        self.date = date.strftime("%Y-%m-%d")
        self.from_lat = from_lat
        self.from_long = from_long
        self.to_lat = to_lat
        self.to_long = to_long
        self.fare = fare
        self.distance = distance

    @staticmethod
    def create(
        passenger_id: str,
        from_lat: float,
        from_long: float,
        to_long: float,
        to_lat: float,
    ):
        ride_id = str(uuid4())
        driver_id = ""
        status = "requested"
        date = datetime.today()
        return Ride(
            ride_id,
            passenger_id,
            driver_id,
            status,
            date,
            from_lat,
            from_long,
            to_lat,
            to_long,
            None,
            None,
        )

    def accept(self, driver_id: str):
        self.driver_id = driver_id
        self.status = "accepted"

    def start(self):
        self.status = "in_progress"

    def get_status(self) -> str:
        return self.status

    def get_driver_id(self) -> Optional[str]:
        return self.driver_id
