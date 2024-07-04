from abc import ABC, abstractmethod


class RideDAO(ABC):
    def __init__(self) -> None: ...

    @abstractmethod
    async def save(self, ride_infos): ...

    @abstractmethod
    async def get_ride(self, ride_id: str): ...

    @abstractmethod
    async def get_ride_by_passenger_id(self, passenger_id: str): ...

    @abstractmethod
    async def update(self, ride_infos): ...
