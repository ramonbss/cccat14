# conftest.py
import pytest
from src.application.usecase.finish_ride import FinishRide
from src.infra.database.sqlite_adapter import SqliteAdapter
from random import randint
from src.infra.repository.AccountRepositoryDatabase import AccountRepositoryDatabase
from src.application.usecase.update_position import UpdatePosition
from src.application.usecase.accept_ride import AcceptRide
from src.application.usecase.signup import Signup
from src.application.usecase.request_ride import RequestRide
from src.infra.repository.PositionRepositoryDatabase import PositionRepositoryDatabase
from src.infra.repository.RideRepositoryDatabase import RideRepositoryDatabase
from random import randint

from src.application.usecase.start_ride import StartRide


unique_counter = 97


@pytest.fixture
def database_connection():
    connection = SqliteAdapter()
    yield connection
    connection.close()


@pytest.fixture
def account_dao(database_connection):
    return AccountRepositoryDatabase(database_connection)


@pytest.fixture
def request_ride_dao():
    return RideRepositoryDatabase()


@pytest.fixture
def position_repository(database_connection):
    return PositionRepositoryDatabase(database_connection)


@pytest.fixture
def signup(account_dao):
    return Signup(account_dao)


@pytest.fixture
def request_ride(request_ride_dao, account_dao):
    return RequestRide(request_ride_dao, account_dao)


@pytest.fixture
def accept_ride(request_ride_dao, account_dao):
    return AcceptRide(request_ride_dao, account_dao)


@pytest.fixture
def start_ride(request_ride_dao, account_dao):
    return StartRide(request_ride_dao, account_dao)


@pytest.fixture
def finish_ride(request_ride_dao, position_repository):
    return FinishRide(request_ride_dao, position_repository)


@pytest.fixture
def update_position(request_ride_dao, position_repository):
    return UpdatePosition(request_ride_dao, position_repository)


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
