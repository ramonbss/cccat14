from src.domain.Name import Name
import pytest


def test_valid_name():
    name = Name("John Doe")
    assert name.value == "John Doe"


def test_invalid_name():
    with pytest.raises(ValueError, match="Invalid name"):
        Name("John")
