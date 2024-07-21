import pytest
from src.domain.cpf_validator import validate_cpf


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
    assert validate_cpf("") == False
    assert validate_cpf(None) == False


def test_cpf_has_all_equal_characters(input_signup_unique):
    assert validate_cpf("1" * 11) == False


@pytest.mark.parametrize(
    "valid_cpfs",
    ["97456321558", "124.318.060-90", "332.173.790-63", "422.111.850-45"],
)
def test_cpf_is_valid(valid_cpfs):
    assert validate_cpf(valid_cpfs) == True


def test_cpf_is_invalid():
    assert validate_cpf("12345678901") == False
    assert validate_cpf("97456321528") == False
