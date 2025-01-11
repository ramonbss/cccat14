import re


class Name:
    def __init__(self, value) -> None:
        if self.is_invalid_name(value):
            raise ValueError("Invalid name")
        self.value = value

    def is_invalid_name(self, value):
        return not re.match(r"[a-zA-Z]+ [a-zA-Z]+", value)
