from pydantic import BaseModel


class SignupInfo(BaseModel):
    name: str
    email: str
    cpf: str
    isPassenger: bool
    isDriver: bool
    carPlate: str
    password: str
