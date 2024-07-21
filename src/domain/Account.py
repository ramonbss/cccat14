import re
import uuid

from src.domain.cpf_validator import validate_cpf


class Account:
    def __init__(
        self, account_id, name, email, cpf, car_plate, is_passenger, is_driver
    ) -> None:
        if self.is_invalid_name(name):
            raise ValueError("Invalid name")
        if self.is_invalid_email(email):
            raise ValueError("Invalid email")
        if not validate_cpf(cpf):
            raise ValueError("Invalid cpf")
        if is_driver and self.is_invalid_car_plate(car_plate):
            raise ValueError("Invalid car plate")

        self.account_id = account_id
        self.name = name
        self.email = email
        self.cpf = cpf
        self.car_plate = car_plate
        self.is_passenger = is_passenger
        self.is_driver = is_driver

    @staticmethod
    def create(name, email, cpf, car_plate, is_passenger, is_driver):
        account_id = str(uuid.uuid4())
        return Account(account_id, name, email, cpf, car_plate, is_passenger, is_driver)

    def is_invalid_name(self, name):
        return not re.match(r"[a-zA-Z]+ [a-zA-Z]+", name)

    def is_invalid_email(self, email):
        return not re.match(r"^(.+)@(.+)$", email)

    def is_invalid_car_plate(self, car_plate):
        return not re.match(r"[A-Z]{3}[0-9]{4}", car_plate)
