from abc import ABC, abstractmethod
from typing import Coroutine


class DatabaseConnection(ABC):

    @abstractmethod
    def query(self, query: str, params): ...
    @abstractmethod
    def query_all(self, query: str, params): ...
    @abstractmethod
    def close(self) -> Coroutine[None, None, None]: ...
