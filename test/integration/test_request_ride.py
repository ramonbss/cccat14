import pytest
from src.AccountDAODatabase import AccountDAODatabase
from src.signup import Signup
from src.request_ride import RequestRide
from src.RideDAODatabase import RideDAODatabase
from src.get_ride import GetRide
from random import randint


@pytest.fixture
def signup() -> Signup:
    return Signup(AccountDAODatabase())


@pytest.fixture
def input_signup_unique():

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
async def test_can_request_ride(input_signup_unique, signup):
    signup_result = await signup.execute(input_signup_unique)
    request_ride = RequestRide(RideDAODatabase())
    input_request_ride = {
        "passenger_id": signup_result["accountId"],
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
    output_request_ride = await request_ride.execute(input_request_ride)
    assert output_request_ride["ride_id"]
    ride_id = output_request_ride["ride_id"]
    output_get_ride = await GetRide(RideDAODatabase()).execute(ride_id)
    assert output_get_ride
    assert output_get_ride[1] == input_request_ride["passenger_id"]
