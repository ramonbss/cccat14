import re
import uuid

from src.domain.Cpf import Cpf
from src.domain.Emai import Email
from src.domain.Name import Name
from src.domain.CarPlate import CarPlate


class Account:
    def __init__(
        self,
        account_id,
        name: Name,
        email: Email,
        cpf: Cpf,
        car_plate: CarPlate,
        is_passenger,
        is_driver,
    ) -> None:

        self.account_id = account_id
        self.name = name
        self.email = email
        self.cpf = cpf
        self.car_plate = car_plate
        self.is_passenger = is_passenger
        self.is_driver = is_driver

    @staticmethod
    def create(
        name: str,
        email: str,
        cpf: str,
        car_plate: str,
        is_passenger: bool,
        is_driver: bool,
    ):
        account_id = str(uuid.uuid4())
        return Account(
            account_id,
            Name(name),
            Email(email),
            Cpf(cpf),
            CarPlate(car_plate),
            is_passenger,
            is_driver,
        )
