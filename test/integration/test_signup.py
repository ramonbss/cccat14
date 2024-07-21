import pytest
from src.application.usecase.signup import Signup
from src.application.usecase.get_user_account import GetAccount
from src.infra.repository.AccountRepositoryDatabase import AccountRepositoryDatabase
from src.infra.database.sqlite_adapter import SqliteAdapter


@pytest.fixture
def signup() -> Signup:
    database_connection = SqliteAdapter()
    return Signup(AccountRepositoryDatabase(database_connection))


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
async def test_dont_signup_if_invalid_cpf(input_signup_unique, cpf_values, signup):
    input_signup_unique["cpf"] = cpf_values
    with pytest.raises(ValueError, match="Invalid cpf"):
        await signup.execute(input_signup_unique)


@pytest.mark.asyncio
async def test_dont_signup_if_invalid_email(input_signup, signup):
    input_signup["email"] = "invalid"
    with pytest.raises(ValueError, match="Invalid email"):
        await signup.execute(input_signup)


@pytest.mark.asyncio
async def test_dont_signup_if_invalid_name(input_signup_unique, signup):
    input_signup_unique["name"] = "John"
    with pytest.raises(ValueError, match="Invalid name"):
        await signup.execute(input_signup_unique)


@pytest.mark.asyncio
async def test_dont_signup_if_invalid_carplate(input_signup_unique, signup):
    input_signup_unique["car_plate"] = "CAS203a"
    input_signup_unique["is_driver"] = True
    input_signup_unique["is_passenger"] = False
    with pytest.raises(ValueError, match="Invalid car plate"):
        await signup.execute(input_signup_unique)


@pytest.mark.asyncio
async def test_dont_signup_if_already_exists(input_signup_unique, signup):

    first_signup_response = await signup.execute(input_signup_unique)
    assert first_signup_response
    with pytest.raises(ValueError, match="Duplicated account"):
        await signup.execute(input_signup_unique)


@pytest.mark.asyncio
async def test_user_can_signup(input_signup_unique, signup):
    signup_result = await signup.execute(input_signup_unique)
    print(f"signup result: {signup_result}")
    assert signup_result
    assert "account_id" in signup_result
    created_account = await GetAccount(
        AccountRepositoryDatabase(SqliteAdapter())
    ).execute(input_signup_unique["email"])
    assert created_account
    print(created_account)
    del input_signup_unique["password"]
    print(f"created account: {created_account}")
    for key in input_signup_unique:
        assert input_signup_unique[key] == getattr(created_account, key)
