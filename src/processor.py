def read_input_file(file_path: str) -> list[str]:
    """Read all lines from a plain-text input file.

    Returns a list of lines without trailing newline characters.
    """
    with open(file_path) as f:
        lines = f.readlines()
    return [line.rstrip("\n") for line in lines]


def split_into_entries(lines: list[str]) -> list[tuple[str, str, str, str]]:
    """Group lines into four-line account entries.

    Returns a list of tuples, each containing exactly four lines.
    Raises ValueError if line count is not a multiple of four or if
    every fourth line (the blank separator) is not empty.
    """
    line_count = len(lines)
    if line_count % 4 != 0:
        raise ValueError(f"Line count ({line_count}) must be a multiple of four")

    # Validate that every fourth line is blank (lines 4, 8, 12, ...)
    for i in range(3, len(lines), 4):
        line_num = i + 1  # 1-indexed line number for diagnostic
        if lines[i] != "":
            raise ValueError(
                f"Line {line_num} must be blank (empty separator between entries)"
            )

    entries = []
    for i in range(0, len(lines), 4):
        entry = (
            lines[i],
            lines[i + 1],
            lines[i + 2],
            lines[i + 3],
        )
        entries.append(entry)
    return entries


def process_entries(input_path: str, output_path: str) -> None:
    """Process input file through parse-validate-record pipeline.

    Writes one annotated result line per entry to the output file.
    VALID entries have no annotation, ERR entries are suffixed with ' ERR',
    ILL entries are suffixed with ' ILL'.
    """
    from src.parser import parse_entry
    from src.validator import validate_account

    lines = read_input_file(input_path)
    entries = split_into_entries(lines)

    with open(output_path, "w") as f:
        for entry in entries:
            account_string = parse_entry(entry)
            status = validate_account(account_string)

            if status == "VALID":
                result_line = account_string
            elif status == "ERR":
                result_line = f"{account_string} ERR"
            elif status == "ILL":
                result_line = f"{account_string} ILL"

            f.write(result_line + "\n")
