import re


class Cpf:
    def __init__(self, value: str) -> None:
        if not self._validate_cpf(value):
            raise ValueError("Invalid cpf")
        self.value = value

    def _validate_cpf(self, cpf):
        if not cpf:
            return False
        cpf = self._clean_cpf(cpf)
        if self._is_cpf_invalid_length(cpf):
            return False
        if self._is_all_digits_the_same(cpf):
            return False
        dg1 = self._calcular_digito_cpf(cpf, 10)
        dg2 = self._calcular_digito_cpf(cpf, 11)
        check_digit = self._extract_check_digit(cpf)
        calculated_check_digit = f"{dg1}{dg2}"
        return check_digit == calculated_check_digit

    def _clean_cpf(self, cpf: str):
        return re.sub(r"\D+", "", cpf)

    def _is_cpf_invalid_length(self, cpf: str):
        return len(cpf) != 11

    def _is_all_digits_the_same(self, cpf: str):
        return all(c == cpf[0] for c in cpf)

    def _calcular_digito_cpf(self, cpf: str, fator: int):
        total = 0
        for digito in cpf:
            if fator > 1:
                total += int(digito) * fator
                fator -= 1
        resto = total % 11
        return 0 if resto < 2 else 11 - resto

    def _extract_check_digit(self, cpf: str):
        return cpf[9:]
