from src.AccountDAO import AccountDAO


class GetAccount:
    def __init__(self, accountDAO: AccountDAO) -> None:
        self.accountDAO = accountDAO

    async def execute(self, email: str):
        return await self.accountDAO.get_by_email(email)
