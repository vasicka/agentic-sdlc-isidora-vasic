import pytest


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
    # (0*1 + 8*2 + 7*3 + 6*4 + 5*5 + 4*6 + 3*7 + 2*8 + 1*9) = 156
    # 156 mod 11 = 2 (non-zero)
    # Reused for VALIDATION-BE-002.1-S001, VALIDATION-INFRA-002.2-S002,
    # VALIDATION-STORY-002-S001

    # WHEN
    result = validate_account(account_string)

    # THEN
    assert result == "ERR"


def test_validation_be_001_2_s001_placeholder_string_returns_ill():
    from src.validator import validate_account

    # GIVEN
    account_string = "12345678?"
    # One placeholder at the last position (d9).
    # Reused for VALIDATION-BE-002.1-S003

    # WHEN
    result = validate_account(account_string)

    # THEN
    assert result == "ILL"


def test_validation_be_001_1_s003_correct_positional_weights():
    from src.validator import validate_account

    # GIVEN
    account_string = "100000002"
    # d1=1 (weight 9), d9=2 (weight 1)
    # Correct: 1*9 + 2*1 = 11; 11 mod 11 = 0 -> VALID
    # Reversed would be: 1*1 + 2*9 = 19; 19 mod 11 = 8 -> ERR

    # WHEN
    result = validate_account(account_string)

    # THEN
    assert result == "VALID"


def test_validation_be_001_2_s002_multiple_placeholders_returns_ill():
    from src.validator import validate_account

    # GIVEN
    account_string = "1?3?5?7?9"
    # Multiple placeholders at positions 2, 4, 6, 8
    # All positions: d1=1, d2=?, d3=3, d4=?, d5=5, d6=?, d7=7, d8=?, d9=9

    # WHEN
    result = validate_account(account_string)

    # THEN
    assert result == "ILL"


def test_validation_be_001_2_s003_no_ill_for_all_digit_strings():
    from src.validator import validate_account

    # GIVEN
    account_string_1 = "123456789"
    # All positions contain decimal digits (0-9), no placeholder present
    # Known valid: 165 mod 11 = 0

    account_string_2 = "123456780"
    # All positions contain decimal digits (0-9), no placeholder present
    # Known non-zero checksum: 156 mod 11 = 2

    # WHEN
    result_1 = validate_account(account_string_1)
    result_2 = validate_account(account_string_2)

    # THEN
    assert result_1 == "VALID"
    assert result_2 == "ERR"


def test_validation_infra_001_3_s001_s002_validator_no_file_io(monkeypatch):
    from src.validator import validate_account

    # GIVEN
    with monkeypatch.context() as m:
        m.setattr("builtins.open", None)
        m.setattr("io.open", None)

        # WHEN
        result_valid = validate_account("123456789")
        result_err = validate_account("123456780")
        result_ill = validate_account("12345678?")

        # THEN
        assert result_valid == "VALID"
        assert result_err == "ERR"
        assert result_ill == "ILL"
        # Reused for VALIDATION-INFRA-002.2-S001,
        # VALIDATION-INFRA-002.2-S002


def test_validation_infra_002_1_s002_valid_boundary_verification():
    from src.validator import validate_account

    # GIVEN
    # Known checksum-failing string: 123456780
    # (0*1 + 8*2 + 7*3 + 6*4 + 5*5 + 4*6 + 3*7 + 2*8 + 1*9) = 156
    # 156 mod 11 = 2 (non-zero) -> ERR
    # Corrected check digit: 123456789 gives checksum 165 mod 11 = 0 -> VALID
    # WHEN
    result_err = validate_account("123456780")
    result_valid = validate_account("123456789")

    # THEN
    assert result_err == "ERR"
    assert result_valid == "VALID"


@pytest.mark.parametrize(
    "account",
    [
        "023456789",
        "113456789",
        "122456789",
        "123356789",
        "123446789",
        "123455789",
        "123456689",
        "123456779",
        "123456788",
    ],
)
def test_validation_story_002_s004_err_regardless_of_digit_position(account):
    from src.validator import validate_account

    # GIVEN
    # A valid account with one digit reduced by 1.
    # Original checksum sum: 165.
    # Reducing any digit by 1 subtracts its positional weight,
    # producing a non-zero remainder modulo 11.
    # WHEN
    result = validate_account(account)

    # THEN
    assert result == "ERR"


def test_validation_infra_003_1_s002_all_placeholders_returns_ill():
    from src.validator import validate_account

    # GIVEN
    account_string = "?????????"
    # All nine positions contain placeholder characters
    # Reused for VALIDATION-BE-003.2-S002

    # WHEN
    result = validate_account(account_string)

    # THEN
    assert result == "ILL"


def test_validation_be_003_1_s001_placeholder_first_position_returns_ill():
    from src.validator import validate_account

    # GIVEN
    account_string = "?23456789"
    # Placeholder in the first position (d1).
    # Reused for VALIDATION-BE-003.1-S001

    # WHEN
    result = validate_account(account_string)

    # THEN
    assert result == "ILL"
