import uuid
import re
import aiosqlite
from src.conf.paths import DATABASE_FOLDER
from fastapi import FastAPI
import logging
from src.model.signup_info import SignupInfo
import httpx
from fastapi import HTTPException, Response, status
from src.AccountDAO import AccountDAO

logging.basicConfig(level=logging.WARNING)
logger = logging.getLogger(__name__)

app = FastAPI()


@app.post("/signup/", status_code=status.HTTP_201_CREATED)
async def api_signup(signup_infos: dict, response: Response):
    try:
        server_result = await signup(signup_infos)
        print(f"Server result: {server_result}")
        print(f"Signup input: {signup_infos}")
        return server_result
    except ValueError as exception:
        print(f"Exception occured: {exception}")
        response.status_code = status.HTTP_422_UNPROCESSABLE_ENTITY
        return HTTPException(422, detail=str(exception))


@app.get("/user/{email}")
async def api_get_user_account(email: str):
    result = await get_user_account(email)
    if result:
        return result


def validate_cpf(cpf):
    if not cpf:
        return False
    cpf = clean_cpf(cpf)
    if is_cpf_invalid_length(cpf):
        return False
    if is_all_digits_the_same(cpf):
        return False
    dg1 = calcular_digito_cpf(cpf, 10)
    dg2 = calcular_digito_cpf(cpf, 11)
    check_digit = extract_check_digit(cpf)
    calculated_check_digit = f"{dg1}{dg2}"
    return check_digit == calculated_check_digit


def clean_cpf(cpf: str):
    return re.sub(r"\D+", "", cpf)


def is_cpf_invalid_length(cpf: str):
    return len(cpf) != 11


def is_all_digits_the_same(cpf: str):
    return all(c == cpf[0] for c in cpf)


def calcular_digito_cpf(cpf: str, fator: int):
    total = 0
    for digito in cpf:
        if fator > 1:
            total += int(digito) * fator
            fator -= 1
    resto = total % 11
    return 0 if resto < 2 else 11 - resto


def extract_check_digit(cpf: str):
    return cpf[9:]


async def signup(signup_infos):
    accountDAO = AccountDAO()
    signup_infos["account_id"] = str(uuid.uuid4())
    user_account = await accountDAO.get_by_email(signup_infos["email"])
    if user_account:
        raise ValueError("Duplicated account")
    if is_invalid_name(signup_infos["name"]):
        raise ValueError("Invalid name")
    if is_invalid_email(signup_infos["email"]):
        raise ValueError("Invalid email")
    if not validate_cpf(signup_infos["cpf"]):
        raise ValueError("Invalid cpf")
    if signup_infos["isDriver"] and is_invalid_car_plate(signup_infos["carPlate"]):
        raise ValueError("Invalid car plate")

    await accountDAO.save(signup_infos)
    return {"accountId": signup_infos["account_id"]}


async def get_user_account(email: str):
    accountDAO = AccountDAO()
    return await accountDAO.get_by_email(email)


def is_invalid_name(name):
    return not re.match(r"[a-zA-Z]+ [a-zA-Z]+", name)


def is_invalid_email(email):
    return not re.match(r"^(.+)@(.+)$", email)


def is_invalid_car_plate(car_plate):
    return not re.match(r"[A-Z]{3}[0-9]{4}", car_plate)
