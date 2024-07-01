from src.conf.paths import DATABASE_FOLDER
import aiosqlite
from src.AccountDAO import AccountDAO


class AccountDAODatabase(AccountDAO):
    def __init__(self) -> None: ...

    async def save(self, user_infos):
        database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
        try:
            await database_connection.execute(
                "INSERT INTO cccat14_account (account_id, name, email, cpf, car_plate, is_passenger, is_driver) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (
                    user_infos["account_id"],
                    user_infos["name"],
                    user_infos["email"],
                    user_infos["cpf"],
                    user_infos["carPlate"],
                    bool(user_infos["isPassenger"]),
                    bool(user_infos["isDriver"]),
                ),
            )
            await database_connection.commit()
        finally:
            await database_connection.close()

    async def get_by_email(self, email: str):
        database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
        try:
            async with database_connection.execute(
                "SELECT * FROM cccat14_account WHERE email = ?", (email,)
            ) as cursor:
                return await cursor.fetchone()
        finally:
            await database_connection.close()

    async def get_by_account_id(self, account_id: str):
        database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
        try:
            async with database_connection.execute(
                "SELECT * FROM cccat14_account WHERE account_id = ?", (account_id,)
            ) as cursor:
                return await cursor.fetchone()
        finally:
            await database_connection.close()
