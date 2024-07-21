from abc import ABC, abstractmethod


class HttpServer(ABC):

    @abstractmethod
    def register(self, method: str, url: str, callback: callable): ...
    @abstractmethod
    def listen(self, port: int): ...
