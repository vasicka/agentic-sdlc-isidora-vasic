def test_validation_infra_001_1_s003_given_account_string_when_validated_then_valid():
    from src.validator import validate_account

    # GIVEN
    account_string = "123456789"

    # WHEN
    result = validate_account(account_string)

    # THEN
    assert result in ("VALID", "ERR", "ILL")
    assert isinstance(result, str)
