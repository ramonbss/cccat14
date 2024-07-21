import pytest
import httpx
from src.application.usecase.signup import Signup
from src.infra.repository.AccountRepositoryDatabase import AccountRepositoryDatabase
from src.infra.database.sqlite_adapter import SqliteAdapter

API_ENDPOINT = "http://localhost:8080/"

database_connection = None


@pytest.fixture(autouse=True)
def setup():
    global database_connection
    database_connection = SqliteAdapter()
    yield
    database_connection.close()
    database_connection = None


@pytest.fixture
def input_signup():
    return {
        "name": "John Doe",
        "email": "john.doe@gmail.com",
        "cpf": "97456321558",
        "is_passenger": True,
        "is_driver": False,
        "car_plate": "AAA9999",
        "password": "123456",
    }


@pytest.fixture
def input_signup_unique():
    from random import randint

    random_element = "".join([chr(randint(0, 2) + 97) for _ in range(10)])
    input_signup = {
        "name": f"{random_element}John Doe",
        "email": f"{random_element}john.doe@gmail.com",
        "cpf": "97456321558",
        "is_passenger": True,
        "is_driver": False,
        "password": f"{random_element}123456",
        "car_plate": f"{random_element[:3].upper()}9999",
    }

    return input_signup


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "cpf_values", ["", None, "1" * 11, "123456789", "sfsdfsdf", "123"]
)
async def test_dont_signup_if_invalid_cpf(input_signup_unique, cpf_values):
    input_signup_unique["cpf"] = cpf_values
    with pytest.raises(ValueError, match="Invalid cpf"):
        await Signup(AccountRepositoryDatabase(database_connection)).execute(
            input_signup_unique
        )


@pytest.mark.asyncio
async def test_dont_signup_if_invalid_email(input_signup_unique):
    input_signup_unique["email"] = "invalid"
    with pytest.raises(ValueError, match="Invalid email"):
        await Signup(AccountRepositoryDatabase(database_connection)).execute(
            input_signup_unique
        )


@pytest.mark.asyncio
async def test_dont_signup_if_invalid_name(input_signup_unique):
    http_client = httpx.AsyncClient()

    input_signup_unique["name"] = "John"
    server_result = await http_client.post(
        f"{API_ENDPOINT}signup/", json=input_signup_unique
    )
    print(f"server response: {server_result.json()}")
    assert server_result.status_code == 422
    assert server_result.json()["detail"] == "Invalid name"


@pytest.mark.asyncio
async def test_dont_signup_if_invalid_car_plate(input_signup_unique):
    input_signup_unique["car_plate"] = "CAS203a"
    input_signup_unique["is_driver"] = True
    input_signup_unique["is_passenger"] = False
    http_client = httpx.AsyncClient()
    server_result = await http_client.post(
        f"{API_ENDPOINT}signup/", json=input_signup_unique
    )
    print(f"server response: {server_result.json()}")
    assert server_result.status_code == 422
    assert server_result.json()["detail"] == "Invalid car plate"


@pytest.mark.asyncio
async def test_dont_signup_if_already_exists(input_signup_unique):
    http_client = httpx.AsyncClient()
    first_signup_response = await http_client.post(
        f"{API_ENDPOINT}signup/", json=input_signup_unique
    )

    assert first_signup_response.status_code == 201
    http_client = httpx.AsyncClient()
    server_result = await http_client.post(
        f"{API_ENDPOINT}signup/", json=input_signup_unique
    )
    assert server_result.status_code == 422
    assert server_result.json()["detail"] == "Duplicated account"


@pytest.mark.asyncio
async def test_user_can_signup(input_signup_unique):
    input_signup_unique["car_plate"] = ""
    http_client = httpx.AsyncClient()
    server_result = await http_client.post(
        f"{API_ENDPOINT}signup/", json=input_signup_unique
    )

    assert server_result
    assert server_result.status_code == 201
    signup_result = server_result.json()
    assert "account_id" in signup_result
    assert signup_result["account_id"]
    created_account = await http_client.get(
        f"{API_ENDPOINT}user/{input_signup_unique['email']}"
    )
    assert created_account
    assert created_account.status_code == 200
    created_account = created_account.json()
    print(created_account)

    for key in input_signup_unique:
        if key in ["password"]:
            continue
        assert input_signup_unique[key] == created_account[key]


@pytest.mark.asyncio
async def test_driver_can_signup(input_signup_unique):
    input_signup_unique["is_passenger"] = False
    input_signup_unique["is_driver"] = True
    input_signup_unique["car_plate"] = "ABC1234"
    http_client = httpx.AsyncClient()
    server_result = await http_client.post(
        f"{API_ENDPOINT}signup/", json=input_signup_unique
    )

    assert server_result
    assert server_result.status_code == 201
    signup_result = server_result.json()
    assert "account_id" in signup_result
    assert signup_result["account_id"]
    created_account = await http_client.get(
        f"{API_ENDPOINT}user/{input_signup_unique['email']}"
    )
    assert created_account
    assert created_account.status_code == 200
    created_account = created_account.json()
    print(created_account)

    for key in input_signup_unique:
        if key in ["password"]:
            continue
        assert input_signup_unique[key] == created_account[key]
