import re


class Email:

    def __init__(self, value: str) -> None:
        if self.is_invalid_email(value):
            raise ValueError("Invalid email")
        self.value = value

    def is_invalid_email(self, email):
        return not re.match(r"^(.+)@(.+)$", email)
