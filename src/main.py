import uuid
import re
import aiosqlite
from src.conf.paths import DATABASE_FOLDER


def validate_cpf(cpf):
    if cpf:
        if len(cpf) >= 11 and len(cpf) <= 14:
            # cleaning cpf
            cpf = (
                cpf.replace(".", "").replace(".", "").replace("-", "").replace(" ", "")
            )
            if not all(c == cpf[0] for c in cpf):
                try:
                    d1, d2 = 0, 0
                    dg1, dg2, rest = 0, 0, 0
                    digito = 0
                    for nCount in range(1, len(cpf) - 1):
                        digito = int(cpf[nCount - 1 : nCount])
                        d1 = d1 + (11 - nCount) * digito
                        d2 = d2 + (12 - nCount) * digito
                    rest = d1 % 11
                    dg1 = 0 if rest < 2 else 11 - rest
                    d2 += 2 * dg1
                    rest = d2 % 11
                    dg2 = 0 if rest < 2 else 11 - rest
                    nDigVerific = cpf[len(cpf) - 2 : len(cpf)]
                    nDigResult = f"{dg1}{dg2}"
                    return nDigVerific == nDigResult
                except Exception as e:
                    print(f"Erro !{e}")
                    return False
            else:
                return False
        else:
            return False
    else:
        return False


def is_invalid_name(name):
    return not re.match(r"[a-zA-Z]+ [a-zA-Z]+", name)


def is_invalid_email(email):
    return not re.match(r"^(.+)@(.+)$", email)


def is_invalid_car_plate(car_plate):
    return not re.match(r"[A-Z]{3}[0-9]{4}", car_plate)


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
