from src.domain.Account import Account

from src.infra.repository.AccountRepositoryDatabase import AccountRepositoryDatabase


class Signup:

    def __init__(self, account_repository: AccountRepositoryDatabase) -> None:
        self.account_repository = account_repository

    async def execute(self, signup_infos):
        existent_account = await self.account_repository.get_by_email(
            signup_infos["email"]
        )
        if existent_account:
            raise ValueError("Duplicated account")

        account = Account.create(
            signup_infos["name"],
            signup_infos["email"],
            signup_infos["cpf"],
            signup_infos["car_plate"],
            signup_infos["is_passenger"],
            signup_infos["is_driver"],
        )
        await self.account_repository.save(account)

        return {"account_id": account.account_id}
