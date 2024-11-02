import pytest
from src.application.repository.PositionRepository import PositionRepository
from src.application.usecase.update_position import UpdatePosition
from src.infra.repository.AccountRepositoryDatabase import AccountRepositoryDatabase
from src.application.usecase.accept_ride import AcceptRide
from src.application.usecase.signup import Signup
from src.application.usecase.request_ride import RequestRide
from src.infra.repository.PositionRepositoryDatabase import PositionRepositoryDatabase
from src.infra.repository.RideRepositoryDatabase import RideRepositoryDatabase
from src.application.usecase.get_ride import GetRide
from random import randint

from src.infra.database.sqlite_adapter import SqliteAdapter
from src.application.usecase.start_ride import StartRide

account_dao = None
request_ride_dao = None
signup = None
request_ride = None
accept_ride = None
start_ride = None
database_connection = None
update_position = None
position_repository = None


@pytest.fixture(autouse=True)
def setup():
    global account_dao, request_ride_dao, signup, request_ride, accept_ride, start_ride, database_connection, update_position, position_repository
    database_connection = SqliteAdapter()
    account_dao = AccountRepositoryDatabase(database_connection)
    request_ride_dao = RideRepositoryDatabase()
    position_repository = PositionRepositoryDatabase(database_connection)
    signup = Signup(account_dao)
    request_ride = RequestRide(request_ride_dao, account_dao)
    accept_ride = AcceptRide(request_ride_dao, account_dao)
    start_ride = StartRide(request_ride_dao, account_dao)
    update_position = UpdatePosition(request_ride_dao, position_repository)
    yield
    account_dao = None
    request_ride_dao = None
    signup = None
    request_ride = None
    accept_ride = None
    start_ride = None
    database_connection.close()
    database_connection = None
    update_position = None
    position_repository = None


@pytest.fixture
def input_passenger_signup_unique():

    random_element = "".join([chr(randint(0, 2) + 97) for _ in range(10)])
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


@pytest.fixture
def input_driver_signup_unique():

    random_element = "".join([chr(randint(0, 2) + 97) for _ in range(10)])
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


@pytest.mark.asyncio
async def test_can_accept_a_ride(
    input_passenger_signup_unique, input_driver_signup_unique
):
    output_signup_passenger_result = await signup.execute(input_passenger_signup_unique)
    input_request_ride = {
        "passenger_id": output_signup_passenger_result["account_id"],
        "driver_id": "".join([chr(randint(0, 2) + 97) for _ in range(10)]),
        "fare": "",
        "distance": "",
        "status": "",
        "from_lat": 0,
        "from_long": 0,
        "to_lat": 0,
        "to_long": 0,
    }
    output_request_ride = await request_ride.execute(input_request_ride)
    output_signup_driver = await signup.execute(input_driver_signup_unique)
    input_accept_ride = {
        "ride_id": output_request_ride["ride_id"],
        "driver_id": output_signup_driver["account_id"],
    }

    await accept_ride.execute(input_accept_ride)
    ride_id = output_request_ride["ride_id"]
    input_start_ride = {"ride_id": ride_id}
    await start_ride.execute(input_start_ride)

    input_update_position1 = {
        "ride_id": ride_id,
        "lat": -27.584905257808835,
        "long": -48.545022195325124,
    }
    await update_position.execute(input_update_position1)

    input_update_position2 = {
        "ride_id": ride_id,
        "lat": -27.496887588317275,
        "long": -48.5222234807851476,
    }
    await update_position.execute(input_update_position2)

    output_get_ride = await GetRide(request_ride_dao, position_repository).execute(
        ride_id
    )
    assert output_get_ride["status"] == "in_progress"
    assert output_get_ride["distance"] == 10
