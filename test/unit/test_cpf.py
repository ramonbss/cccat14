import pytest
from src.domain.Cpf import Cpf


@pytest.mark.parametrize(
    "valid_cpfs",
    ["97456321558", "124.318.060-90", "332.173.790-63", "422.111.850-45"],
)
def test_cpf_is_valid(valid_cpfs):
    assert Cpf(valid_cpfs) is not None


@pytest.mark.parametrize(
    "invalid_cpfs",
    ["", None, "12345678901", "97456321528", "111", "111111111111", "1111111111"],
)
def test_cpf_is_invalid(invalid_cpfs):
    with pytest.raises(ValueError, match="Invalid cpf"):
        Cpf(invalid_cpfs)
