from abc import ABC, abstractmethod
from .Ride import Ride


class RideStatus(ABC):

    def __init__(self, ride: Ride) -> None:
        super().__init__()
        self.ride = ride
        self.value: str = ""

    @abstractmethod
    def request(self):
        self._raise_invalid_status()

    @abstractmethod
    def accept(self):
        self._raise_invalid_status()

    @abstractmethod
    def start(self):
        self._raise_invalid_status()

    @abstractmethod
    def finish(self):
        self._raise_invalid_status()

    def _raise_invalid_status(self):
        raise Exception(f"Invalid status for this ride '{{{self.value}}}'")


class RequestedStatus(RideStatus):
    def __init__(self, ride: Ride) -> None:
        super().__init__(ride)
        self.value = "requested"

    def accept(self):
        self.ride._status = AcceptedStatus(self.ride)

    def request(self):
        return super().request()

    def start(self):
        return super().start()

    def finish(self):
        return super().finish()


class AcceptedStatus(RideStatus):
    def __init__(self, ride: Ride) -> None:
        super().__init__(ride)
        self.value = "accepted"

    def start(self):
        self.ride._status = InProgressStatus(self.ride)

    def request(self):
        return super().request()

    def accept(self):
        return super().accept()

    def finish(self):
        return super().finish()


class InProgressStatus(RideStatus):
    def __init__(self, ride: Ride) -> None:
        super().__init__(ride)
        self.value = "in_progress"

    def request(self):
        return super().request()

    def start(self):
        return super().start()

    def accept(self):
        return super().accept()

    def finish(self):
        self.ride._status = CompletedStatus(self.ride)


class CompletedStatus(RideStatus):
    def __init__(self, ride: Ride) -> None:
        super().__init__(ride)
        self.value = "completed"

    def request(self):
        return super().request()

    def start(self):
        return super().start()

    def accept(self):
        return super().accept()

    def finish(self):
        return super().finish()


class RideStatusFactory:

    @staticmethod
    def create(status: str, ride: Ride):
        if status == "requested":
            return RequestedStatus(ride)
        elif status == "accepted":
            return AcceptedStatus(ride)
        elif status == "in_progress":
            return InProgressStatus(ride)
        elif status == "completed":
            return CompletedStatus(ride)
        else:
            raise Exception(f"Status not found '{{{status}}}'")
