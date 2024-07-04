import pytest
from src.AccountDAODatabase import AccountDAODatabase
from src.accept_ride import AcceptRide
from src.signup import Signup
from src.request_ride import RequestRide
from src.RideDAODatabase import RideDAODatabase
from src.get_ride import GetRide
from random import randint

account_dao = None
request_ride_dao = None
signup = None
request_ride = None
accept_ride = None


@pytest.fixture(autouse=True)
def setup():
    global account_dao, request_ride_dao, signup, request_ride, accept_ride
    account_dao = AccountDAODatabase()
    request_ride_dao = RideDAODatabase()
    signup = Signup(account_dao)
    request_ride = RequestRide(request_ride_dao, account_dao)
    accept_ride = AcceptRide(request_ride_dao, account_dao)
    yield
    account_dao = None
    request_ride_dao = None
    signup = None
    request_ride = None
    accept_ride = None


@pytest.fixture
def signup() -> Signup:
    return Signup(AccountDAODatabase())


@pytest.fixture
def input_passenger_signup_unique():

    random_element = "".join([chr(randint(0, 2) + 97) for _ in range(10)])
    input_signup = {
        "name": f"{random_element}John Doe",
        "email": f"{random_element}john.doe@gmail.com",
        "cpf": "97456321558",
        "isPassenger": True,
        "isDriver": False,
        "password": f"{random_element}123456",
        "carPlate": "",
    }

    return input_signup


@pytest.fixture
def input_driver_signup_unique():

    random_element = "".join([chr(randint(0, 2) + 97) for _ in range(10)])
    input_signup = {
        "name": f"{random_element}John Doe",
        "email": f"{random_element}john.doe@gmail.com",
        "cpf": "97456321558",
        "isPassenger": False,
        "isDriver": True,
        "password": f"{random_element}123456",
        "carPlate": f"{random_element[:3].upper()}9999",
    }

    return input_signup


@pytest.mark.asyncio
async def test_can_accept_a_ride(
    input_passenger_signup_unique, input_driver_signup_unique, signup
):
    output_signup_passenger_result = await signup.execute(input_passenger_signup_unique)
    input_request_ride = {
        "passenger_id": output_signup_passenger_result["accountId"],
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
        "driver_id": output_signup_driver["accountId"],
    }

    await accept_ride.execute(input_accept_ride)

    ride_id = output_request_ride["ride_id"]
    output_get_ride = await GetRide(request_ride_dao).execute(ride_id)
    assert output_get_ride["status"] == "accepted"
    assert output_get_ride["driver_id"] == output_signup_driver["accountId"]


@pytest.mark.asyncio
async def test_cant_accept_a_ride_if_not_driver(
    input_passenger_signup_unique, input_driver_signup_unique, signup
):
    second_input_passenger = dict(input_driver_signup_unique)
    second_input_passenger["isPassenger"] = True
    second_input_passenger["isDriver"] = False

    output_signup_passenger_result = await signup.execute(input_passenger_signup_unique)
    input_request_ride = {
        "passenger_id": output_signup_passenger_result["accountId"],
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
    output_signup_invalid_driver = await signup.execute(second_input_passenger)
    input_accept_ride = {
        "ride_id": output_request_ride["ride_id"],
        "driver_id": output_signup_invalid_driver["accountId"],
    }

    with pytest.raises(ValueError, match="Only drivers can accept a ride"):
        await accept_ride.execute(input_accept_ride)
