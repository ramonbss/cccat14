from fastapi import FastAPI, HTTPException, Response, status
from fastapi.responses import JSONResponse
from src.infra.http.FastApiAdapter import FastApiAdapter
from src.application.usecase.signup import Signup
from src.infra.repository.AccountRepositoryDatabase import AccountRepositoryDatabase
from src.application.usecase.get_user_account import GetAccount
from src.infra.database.sqlite_adapter import SqliteAdapter

app = FastAPI()
database_connection = SqliteAdapter()
account_database = AccountRepositoryDatabase(database_connection)

fast_api_adapter = FastApiAdapter()


async def api_signup(signup_infos: dict):
    print(f"\n\n\n\n\api sign up params: {signup_infos}")
    server_result = await Signup(account_database).execute(signup_infos)
    print(f"Server result: {server_result}")
    print(f"Signup input: {signup_infos}")
    return server_result


fast_api_adapter.register(
    "post",
    "/signup/",
    api_signup,
    status_code=status.HTTP_201_CREATED,
)


async def api_get_user_account(input: dict):
    email = input.get("email")
    print(f"\n\n\n\n\napi get user: {email}")
    result = await GetAccount(account_database).execute(email)
    if result:
        return result


fast_api_adapter.register("get", "/user/{email}", api_get_user_account)


if __name__ == "__main__":
    fast_api_adapter.listen(8080)
