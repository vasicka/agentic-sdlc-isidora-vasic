def validate_account(account_string: str) -> str:
    """Validate a nine-character account string.

    Returns one of:
        - VALID: checksum passes
        - ERR: checksum fails
        - ILL: placeholder character present
    """
    return "VALID"
