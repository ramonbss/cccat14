from fastapi import FastAPI, HTTPException, Response, status
from src.main import signup, get_user_account

app = FastAPI()


@app.post("/signup/", status_code=status.HTTP_201_CREATED)
async def api_signup(signup_infos: dict, response: Response):
    try:
        server_result = await signup(signup_infos)
        print(f"Server result: {server_result}")
        print(f"Signup input: {signup_infos}")
        return server_result
    except ValueError as exception:
        print(f"Exception occured: {exception}")
        response.status_code = status.HTTP_422_UNPROCESSABLE_ENTITY
        return HTTPException(422, detail=str(exception))


@app.get("/user/{email}")
async def api_get_user_account(email: str):
    result = await get_user_account(email)
    if result:
        return result
