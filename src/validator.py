def validate_account(account_string: str) -> str:
    """Validate a nine-character account string.

    Returns one of:
        - VALID: checksum passes
        - ERR: checksum fails
        - ILL: placeholder character present
    """
    # Check for placeholder first (per architecture: ILL before checksum)
    if "?" in account_string:
        return "ILL"

    # Calculate mod-11 checksum
    weighted_sum = sum(
        int(account_string[8 - i])
        * (i + 1)  # d9=position 8, weight 1; d1=position 0, weight 9
        for i in range(9)
    )
    checksum = weighted_sum % 11

    if checksum == 0:
        return "VALID"
    return "ERR"
