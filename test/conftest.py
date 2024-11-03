# conftest.py
import pytest
import asyncio
from src.infra.database.sqlite_adapter import SqliteAdapter
from random import randint

unique_counter = 97


@pytest.fixture(scope="session", autouse=True)
def update_counter():
    global unique_counter
    unique_counter += 1
    if unique_counter > 122:
        unique_counter(97)


@pytest.fixture(scope="function")
def input_passenger_signup_unique():

    random_element = chr(unique_counter) + "".join(
        [chr(randint(97, 122)) for _ in range(10)]
    )
    input_signup = {
        "name": f"{random_element}John Doe",
        "email": f"{random_element}john.doe@gmail.com",
        "cpf": "97456321558",
        "is_passenger": True,
        "is_driver": False,
        "password": f"{random_element}123456",
        "car_plate": "",
    }

    return input_signup


@pytest.fixture(scope="function")
def input_driver_signup_unique():

    random_element = chr(unique_counter) + "".join(
        [chr(randint(97, 122)) for _ in range(10)]
    )
    input_signup = {
        "name": f"{random_element}John Doe",
        "email": f"{random_element}john.doe@gmail.com",
        "cpf": "97456321558",
        "is_passenger": False,
        "is_driver": True,
        "password": f"{random_element}123456",
        "car_plate": f"{random_element[:3].upper()}9999",
    }

    return input_signup


@pytest.fixture
def input_signup_unique():

    random_element = chr(unique_counter) + "".join(
        [chr(randint(97, 122)) for _ in range(10)]
    )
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


# @pytest.fixture(scope="session", autouse=True)
# async def setup_database():
#     # This fixture will run before any tests in the session
#     #adapter = SqliteAdapter()

#     # Run your script here, for example, to clear all rows
#     #await asyncio.run(adapter.clear_all_rows())

#     #adapter.close()
#     yield  # This allows the tests to run after the setup

#     # Optionally, you can add teardown code here if needed
#     # e.g., close the database connection if necessary
