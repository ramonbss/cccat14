from abc import ABC, abstractmethod
from typing import Optional

from src.domain.Ride import Ride


class RideRepository(ABC):
    def __init__(self) -> None: ...

    @abstractmethod
    async def save(self, ride_infos): ...

    @abstractmethod
    async def get_ride(self, ride_id: str) -> Optional[Ride]: ...

    @abstractmethod
    async def get_active_ride_by_passenger_id(
        self, passenger_id: str
    ) -> Optional[Ride]: ...

    @abstractmethod
    async def update(self, ride_infos): ...
