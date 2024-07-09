from fastapi import FastAPI, HTTPException, Response, status
from src.signup import Signup
from src.AccountRepositoryDatabase import AccountRepositoryDatabase
from src.get_user_account import GetAccount

app = FastAPI()
account_database = AccountRepositoryDatabase()


@app.post("/signup/", status_code=status.HTTP_201_CREATED)
async def api_signup(signup_infos: dict, response: Response):
    try:
        server_result = await Signup(account_database).execute(signup_infos)
        print(f"Server result: {server_result}")
        print(f"Signup input: {signup_infos}")
        return server_result
    except ValueError as exception:
        print(f"Exception occured: {exception}")
        response.status_code = status.HTTP_422_UNPROCESSABLE_ENTITY
        return HTTPException(422, detail=str(exception))


@app.get("/user/{email}")
async def api_get_user_account(email: str):
    result = await GetAccount(account_database).execute(email)
    if result:
        return result
