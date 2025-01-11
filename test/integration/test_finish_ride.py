import pytest
from src.application.usecase.get_ride import GetRide
from random import randint


@pytest.mark.asyncio
async def test_can_finish_a_ride(
    input_passenger_signup_unique,
    input_driver_signup_unique,
    signup,
    request_ride,
    accept_ride,
    start_ride,
    update_position,
    request_ride_dao,
    position_repository,
    finish_ride,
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

    input_finish_ride = {"ride_id": output_request_ride["ride_id"]}
    await finish_ride.execute(input_finish_ride)

    output_get_ride = await GetRide(request_ride_dao, position_repository).execute(
        ride_id
    )
    assert output_get_ride["status"] == "completed"
    assert output_get_ride["distance"] == 10
    assert output_get_ride["fare"] == 21
