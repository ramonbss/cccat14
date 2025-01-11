import re


class CarPlate:
    def __init__(self, value) -> None:
        if value and self.is_invalid_car_plate(value):
            raise ValueError("Invalid car plate")
        self.value = value

    def is_invalid_car_plate(self, car_plate):
        return not re.match(r"[A-Z]{3}[0-9]{4}", car_plate)
