import pytest
from src.signup import Signup
from src.get_user_account import GetAccount
from src.AccountDAODatabase import AccountDAODatabase


@pytest.fixture
def signup() -> Signup:
    return Signup(AccountDAODatabase())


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


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "cpf_values", ["", None, "1" * 11, "123456789", "sfsdfsdf", "123"]
)
async def test_dont_signup_if_invalid_cpf(input_signup, cpf_values, signup):
    input_signup["cpf"] = cpf_values
    with pytest.raises(ValueError, match="Invalid cpf"):
        await signup.execute(input_signup)


@pytest.mark.asyncio
async def test_dont_signup_if_invalid_email(input_signup, signup):
    input_signup["email"] = "invalid"
    with pytest.raises(ValueError, match="Invalid email"):
        await signup.execute(input_signup)


@pytest.mark.asyncio
async def test_dont_signup_if_invalid_name(input_signup, signup):
    input_signup["name"] = "John"
    with pytest.raises(ValueError, match="Invalid name"):
        await signup.execute(input_signup)


@pytest.mark.asyncio
async def test_dont_signup_if_invalid_carplate(input_signup, signup):
    input_signup["carPlate"] = "CAS203a"
    input_signup["isDriver"] = True
    input_signup["isPassenger"] = False
    with pytest.raises(ValueError, match="Invalid car plate"):
        await signup.execute(input_signup)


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
    assert "accountId" in signup_result
    assert signup_result["accountId"]
    created_account = await GetAccount(AccountDAODatabase()).execute(
        input_signup_unique["email"]
    )
    assert created_account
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
