from typing import Awaitable, Optional
from src.Account import Account
from src.conf.paths import DATABASE_FOLDER
import aiosqlite
from src.AccountRepository import AccountRepository


class AccountRepositoryDatabase(AccountRepository):
    def __init__(self) -> None: ...

    async def save(self, user_infos: Account):
        database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
        try:
            await database_connection.execute(
                "INSERT INTO cccat14_account (account_id, name, email, cpf, car_plate, is_passenger, is_driver) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (
                    user_infos.account_id,
                    user_infos.name,
                    user_infos.email,
                    user_infos.cpf,
                    user_infos.car_plate,
                    bool(user_infos.is_passenger),
                    bool(user_infos.is_driver),
                ),
            )
            await database_connection.commit()
        finally:
            await database_connection.close()

    async def get_by_email(self, email: str) -> Optional[Account]:
        database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
        database_connection.row_factory = self._dict_factory
        try:
            async with database_connection.execute(
                "SELECT * FROM cccat14_account WHERE email = ?", (email,)
            ) as cursor:
                result = await cursor.fetchone()
                return Account(**result) if result else None

        finally:
            await database_connection.close()

    async def get_by_account_id(self, account_id: str) -> Optional[Account]:
        database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
        database_connection.row_factory = self._dict_factory
        try:
            async with database_connection.execute(
                "SELECT * FROM cccat14_account WHERE account_id = ?", (account_id,)
            ) as cursor:
                result = await cursor.fetchone()
                return Account(**result) if result else None
        finally:
            await database_connection.close()

    def _dict_factory(self, cursor, row):
        dictionary = {}
        for idx, col in enumerate(cursor.description):
            dictionary[col[0]] = row[idx]
        return dictionary
