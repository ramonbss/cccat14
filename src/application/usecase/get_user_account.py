from src.application.repository.AccountRepository import AccountRepository


class GetAccount:
    def __init__(self, account_repository: AccountRepository) -> None:
        self.account_repository = account_repository

    async def execute(self, email: str):
        return await self.account_repository.get_by_email(email)
