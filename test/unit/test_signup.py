import pytest
from src.application.usecase.signup import Signup
from src.application.usecase.get_user_account import GetAccount
from unittest.mock import AsyncMock
from src.application.repository.AccountRepository import AccountRepository
from src.infra.repository.AccountRepositoryDatabase import AccountRepositoryDatabase
from src.infra.database.sqlite_adapter import SqliteAdapter

database_connection = None


@pytest.fixture(autouse=True)
def setup():
    global database_connection
    database_connection = SqliteAdapter()
    yield
    database_connection.close()
    database_connection = None


@pytest.fixture
def signup() -> Signup:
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
async def test_dont_signup_if_invalid_cpf(input_signup, cpf_values, signup, mocker):
    input_signup["cpf"] = cpf_values
    mock_get_by_email = mocker.patch.object(
        signup.account_repository, "get_by_email", new_callable=AsyncMock
    )
    mock_get_by_email.return_value = None
    with pytest.raises(ValueError, match="Invalid cpf"):
        await signup.execute(input_signup)


@pytest.mark.asyncio
async def test_dont_signup_if_invalid_email(input_signup, signup, mocker):
    input_signup["email"] = "invalid"
    mock_get_by_email = mocker.patch.object(
        signup.account_repository, "get_by_email", new_callable=AsyncMock
    )
    mock_get_by_email.return_value = None
    with pytest.raises(ValueError, match="Invalid email"):
        await signup.execute(input_signup)


@pytest.mark.asyncio
async def test_dont_signup_if_invalid_name(input_signup, signup, mocker):
    input_signup["name"] = "John"
    mock_get_by_email = mocker.patch.object(
        signup.account_repository, "get_by_email", new_callable=AsyncMock
    )
    mock_get_by_email.return_value = None
    with pytest.raises(ValueError, match="Invalid name"):
        await signup.execute(input_signup)


@pytest.mark.asyncio
async def test_dont_signup_if_invalid_carplate(input_signup, signup, mocker):
    input_signup["car_plate"] = "CAS203a"
    input_signup["is_driver"] = True
    input_signup["is_passenger"] = False
    mock_get_by_email = mocker.patch.object(
        signup.account_repository, "get_by_email", new_callable=AsyncMock
    )
    mock_get_by_email.return_value = None
    with pytest.raises(ValueError, match="Invalid car plate"):
        await signup.execute(input_signup)


@pytest.mark.asyncio
async def test_dont_signup_if_already_exists(input_signup_unique, signup, mocker):
    mock_save = mocker.patch.object(
        signup.account_repository, "save", new_callable=AsyncMock
    )
    mock_save.return_value = None
    mock_get_by_email = mocker.patch.object(
        signup.account_repository, "get_by_email", new_callable=AsyncMock
    )
    mock_get_by_email.return_value = None

    first_signup_response = await signup.execute(input_signup_unique)
    assert first_signup_response
    mock_get_by_email.return_value = input_signup_unique
    with pytest.raises(ValueError, match="Duplicated account"):
        await signup.execute(input_signup_unique)


@pytest.mark.asyncio
async def test_user_can_signup(input_signup_unique, signup, mocker):
    mock_save = mocker.patch.object(
        signup.account_repository, "save", new_callable=AsyncMock
    )
    mock_save.return_value = None
    mock_get_by_email = mocker.patch.object(
        signup.account_repository, "get_by_email", new_callable=AsyncMock
    )
    mock_get_by_email.return_value = None
    signup_result = await signup.execute(input_signup_unique)
    print(f"signup result: {signup_result}")
    assert signup_result
    assert "account_id" in signup_result
    assert signup_result["account_id"]
    account = GetAccount(AccountRepositoryDatabase(database_connection))
    mock_account_get_by_email = mocker.patch.object(
        account.account_repository, "get_by_email", new_callable=AsyncMock
    )
    del input_signup_unique["password"]
    mock_account_get_by_email.return_value = {
        "account_id": "asdad"
    } | input_signup_unique

    created_account = await account.execute(input_signup_unique["email"])
    assert created_account
    print(f"1Created account: {created_account}")

    del created_account["account_id"]
    for key in created_account:
        assert input_signup_unique[key] == created_account[key]

    mock_account_get_by_email.assert_called_once_with(input_signup_unique["email"])
