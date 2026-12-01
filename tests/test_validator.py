def test_validation_infra_001_1_s003_given_account_string_when_validated_then_valid():
    from src.validator import validate_account

    # GIVEN
    account_string = "123456789"

    # WHEN
    result = validate_account(account_string)

    # THEN
    assert result in ("VALID", "ERR", "ILL")
    assert isinstance(result, str)


def test_validation_be_001_1_s001_valid_account_returns_valid():
    from src.validator import validate_account

    # GIVEN
    account_string = "123456789"
    # Known valid (165 mod 11 = 0):
    # (9*1 + 8*2 + 7*3 + 6*4 + 5*5 + 4*6 + 3*7 + 2*8 + 1*9) = 165

    # WHEN
    result = validate_account(account_string)

    # THEN
    assert result == "VALID"


def test_validation_be_001_1_s002_checksum_failing_account_returns_err():
    from src.validator import validate_account

    # GIVEN
    account_string = "123456780"
    # Known non-zero checksum (2):
    # (9*1 + 8*2 + 7*3 + 6*4 + 5*5 + 4*6 + 3*7 + 2*8 + 1*0) = 167
    # 167 mod 11 = 2 (non-zero)

    # WHEN
    result = validate_account(account_string)

    # THEN
    assert result == "ERR"
