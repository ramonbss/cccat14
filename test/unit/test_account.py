from src.domain.Account import Account


def test_can_create_account():
    account = Account.create(
        "John Doe", "john.doe@gmail.com", "97456321558", "AAA9999", True, False
    )
    assert account.account_id
    assert account.name.value == "John Doe"
    assert account.email.value == "john.doe@gmail.com"
    assert account.cpf.value == "97456321558"
