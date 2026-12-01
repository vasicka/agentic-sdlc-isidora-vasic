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
    Raises ValueError if line count is not a multiple of four.
    """
    if len(lines) % 4 != 0:
        raise ValueError("Line count must be a multiple of four")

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
