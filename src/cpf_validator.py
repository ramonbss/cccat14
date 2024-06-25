import re


def validate_cpf(cpf):
    if not cpf:
        return False
    cpf = clean_cpf(cpf)
    if is_cpf_invalid_length(cpf):
        return False
    if is_all_digits_the_same(cpf):
        return False
    dg1 = calcular_digito_cpf(cpf, 10)
    dg2 = calcular_digito_cpf(cpf, 11)
    check_digit = extract_check_digit(cpf)
    calculated_check_digit = f"{dg1}{dg2}"
    return check_digit == calculated_check_digit


def clean_cpf(cpf: str):
    return re.sub(r"\D+", "", cpf)


def is_cpf_invalid_length(cpf: str):
    return len(cpf) != 11


def is_all_digits_the_same(cpf: str):
    return all(c == cpf[0] for c in cpf)


def calcular_digito_cpf(cpf: str, fator: int):
    total = 0
    for digito in cpf:
        if fator > 1:
            total += int(digito) * fator
            fator -= 1
    resto = total % 11
    return 0 if resto < 2 else 11 - resto


def extract_check_digit(cpf: str):
    return cpf[9:]
