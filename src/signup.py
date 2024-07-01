import uuid
import re
from src.cpf_validator import validate_cpf

from src.AccountDAODatabase import AccountDAODatabase


class Signup:

    def __init__(self, accountDAO: AccountDAODatabase) -> None:
        self.accountDAO = accountDAO

    async def execute(self, signup_infos):
        signup_infos["account_id"] = str(uuid.uuid4())
        user_account = await self.accountDAO.get_by_email(signup_infos["email"])
        if user_account:
            raise ValueError("Duplicated account")
        if self.is_invalid_name(signup_infos["name"]):
            raise ValueError("Invalid name")
        if self.is_invalid_email(signup_infos["email"]):
            raise ValueError("Invalid email")
        if not validate_cpf(signup_infos["cpf"]):
            raise ValueError("Invalid cpf")
        if signup_infos["isDriver"] and self.is_invalid_car_plate(
            signup_infos["carPlate"]
        ):
            raise ValueError("Invalid car plate")

        await self.accountDAO.save(signup_infos)
        return {"accountId": signup_infos["account_id"]}

    def is_invalid_name(self, name):
        return not re.match(r"[a-zA-Z]+ [a-zA-Z]+", name)

    def is_invalid_email(self, email):
        return not re.match(r"^(.+)@(.+)$", email)

    def is_invalid_car_plate(self, car_plate):
        return not re.match(r"[A-Z]{3}[0-9]{4}", car_plate)
