from typing import Awaitable, Optional
from src.domain.Account import Account
from src.conf.paths import DATABASE_FOLDER
import aiosqlite
from src.application.repository.AccountRepository import AccountRepository
from src.infra.database.database_connection import DatabaseConnection


class AccountRepositoryDatabase(AccountRepository):
    def __init__(self, database_connection: DatabaseConnection) -> None:
        self.database_connection = database_connection

    async def save(self, user_infos: Account):
        await self.database_connection.query(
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

    async def get_by_email(self, email: str) -> Optional[Account]:
        result = await self.database_connection.query(
            "SELECT * FROM cccat14_account WHERE email = ?", (email,)
        )
        return Account(**result) if result else None

    async def get_by_account_id(self, account_id: str) -> Optional[Account]:
        result = await self.database_connection.query(
            "SELECT * FROM cccat14_account WHERE account_id = ?", (account_id,)
        )
        return Account(**result) if result else None
