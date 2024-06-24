import uuid
import re
import aiosqlite
from src.conf.paths import DATABASE_FOLDER
from fastapi import FastAPI
import logging
from fastapi import HTTPException, Response, status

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
    database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
    try:
        account_id = str(uuid.uuid4())
        async with database_connection.execute(
            "SELECT * FROM cccat14_account WHERE email = ?", (signup_infos["email"],)
        ) as cursor:
            user_account = await cursor.fetchone()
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

        await database_connection.execute(
            "INSERT INTO cccat14_account (account_id, name, email, cpf, car_plate, is_passenger, is_driver) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                account_id,
                signup_infos["name"],
                signup_infos["email"],
                signup_infos["cpf"],
                signup_infos["carPlate"],
                bool(signup_infos["isPassenger"]),
                bool(signup_infos["isDriver"]),
            ),
        )
        await database_connection.commit()
        return {"accountId": account_id}
    finally:
        await database_connection.close()


async def get_user_account(email: str):
    database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
    try:
        async with database_connection.execute(
            "SELECT * FROM cccat14_account WHERE email = ?", (email,)
        ) as cursor:
            return await cursor.fetchone()
    finally:
        await database_connection.close()


def is_invalid_name(name):
    return not re.match(r"[a-zA-Z]+ [a-zA-Z]+", name)


def is_invalid_email(email):
    return not re.match(r"^(.+)@(.+)$", email)


def is_invalid_car_plate(car_plate):
    return not re.match(r"[A-Z]{3}[0-9]{4}", car_plate)
