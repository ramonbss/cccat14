from src import main
import sqlite3
import pytest
import httpx

API_ENDPOINT = "http://localhost:8080/"


@pytest.fixture
def input_signup():
    return {
        "name": "John Doe",
        "email": "john.doe@gmail.com",
        "cpf": "97456321558",
        "isPassenger": True,
        "isDriver": False,
        "carPlate": "AAA9999",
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
        "isPassenger": True,
        "isDriver": False,
        "password": f"{random_element}123456",
        "carPlate": f"{random_element[:3].upper()}9999",
    }

    return input_signup


def test_cpf_empty():
    assert main.validate_cpf("") == False
    assert main.validate_cpf(None) == False


def test_cpf_has_all_equal_characters(input_signup_unique):
    assert main.validate_cpf("1" * 11) == False


@pytest.mark.parametrize(
    "valid_cpfs",
    ["97456321558", "124.318.060-90", "332.173.790-63", "422.111.850-45"],
)
def test_cpf_is_valid(valid_cpfs):
    assert main.validate_cpf(valid_cpfs) == True


def test_cpf_is_invalid():
    assert main.validate_cpf("12345678901") == False
    assert main.validate_cpf("97456321528") == False


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "cpf_values", ["", None, "1" * 11, "123456789", "sfsdfsdf", "123"]
)
async def test_dont_signup_if_invalid_cpf(input_signup, cpf_values):
    input_signup["cpf"] = cpf_values
    with pytest.raises(ValueError, match="Invalid cpf"):
        await main.signup(input_signup)


@pytest.mark.asyncio
async def test_dont_signup_if_invalid_email(input_signup):
    input_signup["email"] = "invalid"
    with pytest.raises(ValueError, match="Invalid email"):
        await main.signup(input_signup)


@pytest.mark.asyncio
async def test_dont_signup_if_invalid_name(input_signup):
    http_client = httpx.AsyncClient()

    input_signup["name"] = "John"
    server_result = await http_client.post(f"{API_ENDPOINT}signup/", json=input_signup)
    print(f"server response: {server_result.json()}")
    assert server_result.status_code == 422
    assert server_result.json()["detail"] == "Invalid name"


@pytest.mark.asyncio
async def test_dont_signup_if_invalid_carplate(input_signup):
    input_signup["carPlate"] = "CAS203a"
    input_signup["isDriver"] = True
    input_signup["isPassenger"] = False
    http_client = httpx.AsyncClient()
    server_result = await http_client.post(f"{API_ENDPOINT}signup/", json=input_signup)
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
    input_signup_unique["carPlate"] = ""
    http_client = httpx.AsyncClient()
    server_result = await http_client.post(
        f"{API_ENDPOINT}signup/", json=input_signup_unique
    )

    assert server_result
    assert server_result.status_code == 201
    signup_result = server_result.json()
    assert "accountId" in signup_result
    assert signup_result["accountId"]
    created_account = await http_client.get(
        f"{API_ENDPOINT}user/{input_signup_unique['email']}"
    )
    assert created_account
    assert created_account.status_code == 200
    created_account = created_account.json()
    print(created_account)

    keys_to_index = {
        "name": 0,
        "email": 1,
        "cpf": 2,
        "carPlate": 3,
        "isPassenger": 4,
        "isDriver": 5,
    }
    created_account = created_account[1:]
    for key, index in keys_to_index.items():
        print(f"k: {key} - v: {index}")
        assert input_signup_unique[key] == created_account[index]


@pytest.mark.asyncio
async def test_driver_can_signup(input_signup_unique):
    input_signup_unique["isPassenger"] = False
    input_signup_unique["isDriver"] = True
    input_signup_unique["carPlate"] = "ABC1234"
    http_client = httpx.AsyncClient()
    server_result = await http_client.post(
        f"{API_ENDPOINT}signup/", json=input_signup_unique
    )

    assert server_result
    assert server_result.status_code == 201
    signup_result = server_result.json()
    assert "accountId" in signup_result
    assert signup_result["accountId"]
    created_account = await http_client.get(
        f"{API_ENDPOINT}user/{input_signup_unique['email']}"
    )
    assert created_account
    assert created_account.status_code == 200
    created_account = created_account.json()
    print(created_account)

    keys_to_index = {
        "name": 0,
        "email": 1,
        "cpf": 2,
        "carPlate": 3,
        "isPassenger": 4,
        "isDriver": 5,
    }
    created_account = created_account[1:]
    for key, index in keys_to_index.items():
        print(f"k: {key} - v: {index}")
        assert input_signup_unique[key] == created_account[index]
