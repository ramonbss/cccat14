from typing import Coroutine

import aiosqlite
from src.domain.Account import Account
from src.conf.paths import DATABASE_FOLDER
from src.infra.database.database_connection import DatabaseConnection


class SqliteAdapter(DatabaseConnection):

    def __init__(self) -> None:
        super().__init__()

    async def query(self, query: str, params):
        try:
            database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
            database_connection.row_factory = self._dict_factory

            async with database_connection.execute(query, params) as cursor:
                result = await cursor.fetchone()
                await database_connection.commit()
                # return Account(**result) if result else None
                return result
        finally:
            await database_connection.close()

    async def query_all(self, query: str, params):
        try:
            database_connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
            database_connection.row_factory = self._dict_factory

            async with database_connection.execute(query, params) as cursor:
                result = await cursor.fetchall()
                await database_connection.commit()
                # return Account(**result) if result else None
                return result
        finally:
            await database_connection.close()

    def close(self) -> Coroutine[None, None, None]:
        return

    def _dict_factory(self, cursor, row):
        dictionary = {}
        for idx, col in enumerate(cursor.description):
            dictionary[col[0]] = row[idx]
        return dictionary
