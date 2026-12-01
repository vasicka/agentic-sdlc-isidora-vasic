def read_input_file(file_path: str) -> list[str]:
    """Read all lines from a plain-text input file.

    Returns a list of lines without trailing newline characters.
    """
    with open(file_path) as f:
        lines = f.readlines()
    return [line.rstrip("\n") for line in lines]
