import pytest
import httpx
from src.application.usecase.signup import Signup

API_ENDPOINT = "http://localhost:8080/"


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
async def test_dont_signup_if_invalid_carplate(input_signup_unique):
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

    del input_signup_unique["password"]
    print(f"created account: {created_account}")
    print(f"input signup: {input_signup_unique}")
    for key in input_signup_unique:
        print(key)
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

    del input_signup_unique["password"]
    for key in input_signup_unique:
        assert input_signup_unique[key] == created_account[key]
