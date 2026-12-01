def test_processing_be_001_1_s001_read_input_file_returns_lines(tmp_path):
    from src.processor import read_input_file

    # GIVEN
    # A temporary input file with one account entry (4 lines)
    input_file = tmp_path / "input.txt"
    input_file.write_text(
        " _  _  _  _  _  _  _  _  _ \n"
        "| || || || || || || || || |\n"
        "|_||_||_||_||_||_||_||_||_|\n"
        "\n"
    )

    # WHEN
    result = read_input_file(str(input_file))

    # THEN
    # Returns list of lines (without trailing newlines)
    assert result == [
        " _  _  _  _  _  _  _  _  _ ",
        "| || || || || || || || || |",
        "|_||_||_||_||_||_||_||_||_|",
        "",
    ]


def test_processing_be_001_1_s002_handle_missing_input_file_with_diagnostic(tmp_path):
    import pytest

    from src.processor import read_input_file

    # GIVEN
    missing_file = tmp_path / "nonexistent.txt"

    # WHEN / THEN
    with pytest.raises(FileNotFoundError) as exc_info:
        read_input_file(str(missing_file))

    # THEN diagnostic message identifies the missing file
    assert str(missing_file) in str(exc_info.value)


def test_processing_be_001_2_s001_split_lines_into_four_line_entries(tmp_path):
    from src.processor import read_input_file, split_into_entries

    # GIVEN
    # A temporary file with two account entries (8 lines total)
    input_file = tmp_path / "input.txt"
    input_file.write_text(
        " _  _  _  _  _  _  _  _  _ \n"
        "| || || || || || || || || |\n"
        "|_||_||_||_||_||_||_||_||_|\n"
        "\n"
        "    _  _     _  _  _  _  _ \n"
        "  | _| _||_||_ |_   ||_||_|\n"
        "  ||_  _|  | _||_|  ||_| _|\n"
        "\n"
    )

    # WHEN
    lines = read_input_file(str(input_file))
    entries = split_into_entries(lines)

    # THEN
    # Returns two four-line entry tuples
    assert len(entries) == 2
    # Each entry contains exactly four lines
    assert len(entries[0]) == 4
    assert len(entries[1]) == 4
    # First entry
    assert entries[0][0] == " _  _  _  _  _  _  _  _  _ "
    assert entries[0][1] == "| || || || || || || || || |"
    assert entries[0][2] == "|_||_||_||_||_||_||_||_||_|"
    assert entries[0][3] == ""
    # Second entry
    assert entries[1][0] == "    _  _     _  _  _  _  _ "
    assert entries[1][1] == "  | _| _||_||_ |_   ||_||_|"
    assert entries[1][2] == "  ||_  _|  | _||_|  ||_| _|"
    assert entries[1][3] == ""
    # Note: Tuple representation is compatible with Parser.parse_entry interface


def test_processing_be_001_2_s003_reject_file_with_non_multiple_of_four_lines():
    import pytest

    from src.processor import split_into_entries

    # GIVEN
    # A list of lines whose count is not a multiple of 4
    lines = [
        "line1",
        "line2",
        "line3",
    ]

    # WHEN / THEN
    with pytest.raises(ValueError) as exc_info:
        split_into_entries(lines)

    # THEN diagnostic message identifies the format error
    assert "multiple of four" in str(exc_info.value)
