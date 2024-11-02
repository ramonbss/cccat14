from abc import ABC, abstractmethod
from typing import Awaitable

from src.domain.Position import Position


class PositionRepository(ABC):
    @abstractmethod
    async def save(self, position: Position) -> Awaitable: ...
    @abstractmethod
    async def list_by_ride_id(self, ride_id: str) -> Awaitable[list[Position]]: ...
