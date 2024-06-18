from src import main
import sqlite3
import pytest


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


def test_cpf_is_valid(input_signup_unique):
    assert main.validate_cpf(input_signup_unique["cpf"]) == True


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
    input_signup["name"] = "John"
    with pytest.raises(ValueError, match="Invalid name"):
        await main.signup(input_signup)


@pytest.mark.asyncio
async def test_dont_signup_if_invalid_carplate(input_signup):
    input_signup["carPlate"] = "CAS203a"
    input_signup["isDriver"] = True
    input_signup["isPassenger"] = False
    with pytest.raises(ValueError, match="Invalid car plate"):
        await main.signup(input_signup)


@pytest.mark.asyncio
async def test_dont_signup_if_already_exists(input_signup_unique):

    first_signup_response = await main.signup(input_signup_unique)
    assert first_signup_response
    with pytest.raises(ValueError, match="Duplicated account"):
        await main.signup(input_signup_unique)


# @pytest.mark.asyncio
# async def test_user_can_signup(input_signup_unique):
#     signup_result = await main.signup(input_signup_unique)
#     print(f'signup result: {signup_result}')
#     assert signup_result
#     assert 'accountId' in signup_result
#     assert signup_result['accountId']
