from src.AccountDAO import AccountDAO


class GetAccount:
    def __init__(self) -> None:
        self.accountDAO = AccountDAO()

    async def execute(self, email: str):
        return await self.accountDAO.get_by_email(email)
