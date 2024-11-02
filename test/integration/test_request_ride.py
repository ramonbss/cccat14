import pytest
from src.infra.repository.AccountRepositoryDatabase import AccountRepositoryDatabase
from src.application.usecase.signup import Signup
from src.application.usecase.request_ride import RequestRide
from src.infra.repository.RideRepositoryDatabase import RideRepositoryDatabase
from src.infra.repository.PositionRepositoryDatabase import PositionRepositoryDatabase
from src.application.usecase.get_ride import GetRide
from random import randint

from src.infra.database.sqlite_adapter import SqliteAdapter

account_dao = None
request_ride_dao = None
database_connection = None
position_repository = None


@pytest.fixture(autouse=True)
def setup():
    global account_dao, request_ride_dao, database_connection, position_repository
    database_connection = SqliteAdapter()
    account_dao = AccountRepositoryDatabase(database_connection)
    request_ride_dao = RideRepositoryDatabase()
    position_repository = PositionRepositoryDatabase(database_connection)
    yield
    account_dao = None
    request_ride_dao = None
    database_connection.close()
    database_connection = None
    position_repository = None


@pytest.fixture
def signup() -> Signup:
    return Signup(AccountRepositoryDatabase(database_connection))


@pytest.fixture
def input_signup_unique():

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
async def test_can_request_ride(input_signup_unique, signup):
    signup_result = await signup.execute(input_signup_unique)
    request_ride = RequestRide(request_ride_dao, account_dao)
    input_request_ride = {
        "passenger_id": signup_result["account_id"],
        "driver_id": "".join([chr(randint(0, 2) + 97) for _ in range(10)]),
        "distance": "",
        "status": "",
        "from_lat": 0,
        "from_long": 0,
        "to_lat": 0,
        "to_long": 0,
    }
    print(f"Input request ride: {input_request_ride}")
    output_request_ride = await request_ride.execute(input_request_ride)
    assert output_request_ride["ride_id"]
    ride_id = output_request_ride["ride_id"]
    output_get_ride = await GetRide(request_ride_dao, position_repository).execute(
        ride_id
    )
    print(f"Output get_ride {output_get_ride}")
    assert output_get_ride
    assert output_get_ride["passenger_id"] == input_request_ride["passenger_id"]
    assert output_get_ride["status"] == "requested"


@pytest.mark.asyncio
async def test_drivers_cant_request_ride(input_signup_unique, signup):
    input_signup_unique["is_passenger"] = False
    input_signup_unique["is_driver"] = True

    signup_result = await signup.execute(input_signup_unique)
    request_ride = RequestRide(request_ride_dao, account_dao)
    input_request_ride = {
        "passenger_id": signup_result["account_id"],
        "driver_id": "".join([chr(randint(0, 2) + 97) for _ in range(10)]),
        "fare": "",
        "distance": "",
        "status": "",
        "from_lat": 0,
        "from_long": 0,
        "to_lat": 0,
        "to_long": 0,
    }
    print(f"Input request ride: {input_request_ride}")
    with pytest.raises(ValueError, match="Only passengers can request a ride"):
        await request_ride.execute(input_request_ride)


@pytest.mark.asyncio
async def test_cant_request_ride_if_passenger_already_have_an_active_ride(
    input_signup_unique, signup
):
    signup_result = await signup.execute(input_signup_unique)
    request_ride = RequestRide(request_ride_dao, account_dao)
    input_request_ride = {
        "passenger_id": signup_result["account_id"],
        "driver_id": "".join([chr(randint(0, 2) + 97) for _ in range(10)]),
        "fare": "",
        "distance": "",
        "status": "",
        "from_lat": 0,
        "from_long": 0,
        "to_lat": 0,
        "to_long": 0,
    }
    print(f"Input request ride: {input_request_ride}")
    await request_ride.execute(input_request_ride)
    with pytest.raises(ValueError, match="Passenger has an active ride"):
        await request_ride.execute(input_request_ride)


@pytest.mark.asyncio
async def test_cant_request_ride_if_user_dont_exist():
    request_ride = RequestRide(request_ride_dao, account_dao)
    input_request_ride = {
        "passenger_id": "0",
        "driver_id": "".join([chr(randint(0, 2) + 97) for _ in range(10)]),
        "fare": "",
        "distance": "",
        "status": "",
        "from_lat": 0,
        "from_long": 0,
        "to_lat": 0,
        "to_long": 0,
    }
    print(f"Input request ride: {input_request_ride}")
    with pytest.raises(ValueError, match="Account does not exists"):
        await request_ride.execute(input_request_ride)
