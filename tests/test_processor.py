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

    # THEN diagnostic message includes actual line count and expected constraint
    # PROCESSING-BE-004.2-S001: Report line count error with total and expected count
    # PROCESSING-BE-001.2-S003: Reject a file whose line count is not a multiple of four
    assert "3" in str(exc_info.value)  # actual count (N)
    assert "multiple of four" in str(exc_info.value)  # required constraint


def test_processing_infra_004_1_s002_missing_blank_separator_detects_format_error():
    import pytest

    from src.processor import split_into_entries

    # GIVEN
    # A list of lines where a fourth line (blank separator) contains text
    # instead of being empty. This simulates two consecutive glyph rows
    # without a blank separator.
    lines = [
        " _  _  _  _  _  _  _  _  _ ",  # line 1 - glyph row 1
        "| || || || || || || || || |",  # line 2 - glyph row 2
        "|_||_||_||_||_||_||_||_||_|",  # line 3 - glyph row 3
        "some text instead of blank",  # line 4 - SHOULD be blank but contains text
        "    _  _     _  _  _  _  _ ",  # line 5 - glyph row 1 of next entry
        "  | _| _||_||_ |_   ||_||_|",  # line 6 - glyph row 2 of next entry
        "  ||_  _|  | _||_|  ||_| _|",  # line 7 - glyph row 3 of next entry
        "",  # line 8 - blank separator (but it's in wrong position)
    ]

    # WHEN / THEN
    with pytest.raises(ValueError) as exc_info:
        split_into_entries(lines)

    # THEN diagnostic message identifies the missing blank line and its location
    assert "blank" in str(exc_info.value).lower()
    assert "line" in str(exc_info.value).lower()
    # Line 4 (index 3) should be blank but contains text
    assert "4" in str(exc_info.value)


def test_processing_infra_002_1_s002_end_to_end_pipeline_with_annotation(tmp_path):
    from src.processor import process_entries

    # GIVEN
    # A temporary input file with VALID, ERR, and ILL entries
    # OCR glyphs are 3 characters wide, 9 digits per entry = 27 characters per row
    # Entry 1: 000000000 -> VALID (checksum passes)
    # Entry 2: 000000001 -> ERR (checksum fails)
    # Entry 3: 00000000? -> ILL (last digit unrecognised)
    input_file = tmp_path / "input.txt"
    input_file.write_text(
        # Entry 1: 000000000 -> VALID
        " _  _  _  _  _  _  _  _  _ \n"
        "| || || || || || || || || |\n"
        "|_||_||_||_||_||_||_||_||_|\n"
        "\n"
        # Entry 2: 000000001 -> ERR (checksum fails)
        " _  _  _  _  _  _  _  _    \n"
        "| || || || || || || || |  |\n"
        "|_||_||_||_||_||_||_||_|  |\n"
        "\n"
        # Entry 3: 00000000? -> ILL (last digit unrecognised)
        " _  _  _  _  _  _  _  _  _ \n"
        "| || || || || || || || || |\n"
        "|_||_||_||_||_||_||_||_|  |\n"
        "\n"
    )
    output_file = tmp_path / "output.txt"

    # WHEN
    # Full pipeline execution via Processor
    process_entries(str(input_file), str(output_file))

    # THEN
    # Verify complete output file content
    output_lines = output_file.read_text().splitlines()

    # Entry 1: 000000000 VALID (no annotation)
    assert output_lines[0] == "000000000"
    # Entry 2: 000000001 ERR (checksum fails)
    assert output_lines[1] == "000000001 ERR"
    # Entry 3: 00000000? ILL (placeholder present)
    assert output_lines[2] == "00000000? ILL"

    # Verify entry order preserved (no dropped or duplicated entries)
    assert len(output_lines) == 3


def test_processing_story_002_s005_parser_validator_called_once_per_entry(
    tmp_path, monkeypatch
):
    from src.processor import process_entries

    # GIVEN
    # A temporary input file with 3 entries matching the existing end-to-end test
    # Entry 1: 000000000 -> VALID
    # Entry 2: 000000001 -> ERR
    # Entry 3: 00000000? -> ILL
    input_file = tmp_path / "input.txt"
    input_file.write_text(
        # Entry 1: 000000000 -> VALID
        " _  _  _  _  _  _  _  _  _ \n"
        "| || || || || || || || || |\n"
        "|_||_||_||_||_||_||_||_||_|\n"
        "\n"
        # Entry 2: 000000001 -> ERR (checksum fails)
        " _  _  _  _  _  _  _  _    \n"
        "| || || || || || || || |  |\n"
        "|_||_||_||_||_||_||_||_|  |\n"
        "\n"
        # Entry 3: 00000000? -> ILL (last digit unrecognised)
        " _  _  _  _  _  _  _  _  _ \n"
        "| || || || || || || || || |\n"
        "|_||_||_||_||_||_||_||_|  |\n"
        "\n"
    )
    output_file = tmp_path / "output.txt"

    # Track calls to Parser and Validator
    call_log = []  # Alternating (parse, validate) sequence
    parse_calls = []
    validate_calls = []

    # Save original functions
    import src.parser
    import src.validator

    original_parse_entry = src.parser.parse_entry
    original_validate_account = src.validator.validate_account

    # Monkeypatch at module level (where process_entries imports them)
    def spy_parse_entry(entry):
        parse_calls.append(entry)
        call_log.append(("parse", entry))
        return original_parse_entry(entry)

    def spy_validate_account(account_string):
        validate_calls.append(account_string)
        call_log.append(("validate", account_string))
        return original_validate_account(account_string)

    monkeypatch.setattr(src.parser, "parse_entry", spy_parse_entry)
    monkeypatch.setattr(src.validator, "validate_account", spy_validate_account)

    # WHEN
    process_entries(str(input_file), str(output_file))

    # THEN
    # Parser called exactly 3 times
    assert len(parse_calls) == 3

    # Validator called exactly 3 times
    assert len(validate_calls) == 3

    # Alternating order: parse, validate, parse, validate, parse, validate
    assert call_log == [
        ("parse", parse_calls[0]),
        ("validate", validate_calls[0]),
        ("parse", parse_calls[1]),
        ("validate", validate_calls[1]),
        ("parse", parse_calls[2]),
        ("validate", validate_calls[2]),
    ]

    # Entry order preserved: Parser receives four-line entry tuples
    # Entry 1
    assert len(parse_calls[0]) == 4
    assert parse_calls[0][0] == " _  _  _  _  _  _  _  _  _ "
    assert parse_calls[0][1] == "| || || || || || || || || |"
    assert parse_calls[0][2] == "|_||_||_||_||_||_||_||_||_|"
    assert parse_calls[0][3] == ""

    # Entry 2
    assert len(parse_calls[1]) == 4
    assert parse_calls[1][0] == " _  _  _  _  _  _  _  _    "
    assert parse_calls[1][1] == "| || || || || || || || |  |"
    assert parse_calls[1][2] == "|_||_||_||_||_||_||_||_|  |"
    assert parse_calls[1][3] == ""

    # Entry 3
    assert len(parse_calls[2]) == 4
    assert parse_calls[2][0] == " _  _  _  _  _  _  _  _  _ "
    assert parse_calls[2][1] == "| || || || || || || || || |"
    assert parse_calls[2][2] == "|_||_||_||_||_||_||_||_|  |"
    assert parse_calls[2][3] == ""

    # Validator receives exact nine-character account strings
    assert validate_calls[0] == "000000000"
    assert validate_calls[1] == "000000001"
    assert validate_calls[2] == "00000000?"

    # Output written in correct order
    output_lines = output_file.read_text().splitlines()
    assert output_lines[0] == "000000000"
    assert output_lines[1] == "000000001 ERR"
    assert output_lines[2] == "00000000? ILL"
    assert len(output_lines) == 3


def test_processing_infra_004_3_s001_fail_fast_before_parser_validator(
    tmp_path, monkeypatch
):
    import pytest

    from src.processor import process_entries

    # GIVEN
    # A temporary malformed input file (line count 11, not a multiple of 4)
    # with valid OCR entries before the malformed section
    # ENTRY 1: 000000000 (valid, would pass if format was correct)
    # ENTRY 2: 000000000 (valid, would pass if format was correct)
    # ENTRY 3: 000000000 (valid, would pass if format was correct)
    # MALFORMED: missing blank separator after entry 3 (line count is 11, not 12)
    input_file = tmp_path / "input.txt"
    input_file.write_text(
        # Entry 1: 000000000 -> VALID (checksum passes)
        " _  _  _  _  _  _  _  _  _ \n"
        "| || || || || || || || || |\n"
        "|_||_||_||_||_||_||_||_||_|\n"
        "\n"
        # Entry 2: 000000000 -> VALID (checksum passes)
        " _  _  _  _  _  _  _  _  _ \n"
        "| || || || || || || || || |\n"
        "|_||_||_||_||_||_||_||_||_|\n"
        "\n"
        # Entry 3: 000000000 -> VALID (checksum passes)
        " _  _  _  _  _  _  _  _  _ \n"
        "| || || || || || || || || |\n"
        "|_||_||_||_||_||_||_||_||_|\n"
        # Malformed: missing blank separator (line count is 11, not 12)
    )
    output_file = tmp_path / "output.txt"

    # Track if Parser/Validator were called
    parse_called = False
    validate_called = False

    import src.parser
    import src.validator

    original_parse_entry = src.parser.parse_entry
    original_validate_account = src.validator.validate_account

    # Monkeypatch at module level (where process_entries imports them)
    def spy_parse_entry(entry):
        nonlocal parse_called
        parse_called = True
        return original_parse_entry(entry)

    def spy_validate_account(account_string):
        nonlocal validate_called
        validate_called = True
        return original_validate_account(account_string)

    monkeypatch.setattr(src.parser, "parse_entry", spy_parse_entry)
    monkeypatch.setattr(src.validator, "validate_account", spy_validate_account)

    # WHEN / THEN
    with pytest.raises(ValueError) as exc_info:
        process_entries(str(input_file), str(output_file))

    # THEN
    # PROCESSING-STORY-004-S004: Fail-fast before processing any entries
    # PROCESSING-INFRA-004.3-S001: Format validation before Parser is called
    assert "multiple of four" in str(exc_info.value)

    # Parser was never called (format validation failed before entry splitting)
    assert not parse_called, "Parser should not be called when format validation fails"

    # Validator was never called (Parser wasn't called, no account strings to validate)
    assert (
        not validate_called
    ), "Validator should not be called when format validation fails"

    # No output file was created (fail-fast prevents output generation)
    assert (
        not output_file.exists()
    ), "Output file should not be created when format validation fails"


def test_processing_infra_005_1_s002_no_args():
    import subprocess  # nosec B404
    import sys

    # GIVEN
    # A CLI invocation with no arguments
    # WHEN
    # Run CLI via subprocess with no arguments
    result = subprocess.run(  # nosec B603
        [sys.executable, "-m", "src.cli"],
        capture_output=True,
        text=True,
        check=False,
    )

    # THEN
    # PROCESSING-INFRA-005.1-S002: Test confirms a diagnostic and non-zero exit
    # PROCESSING-BE-005.1-S002: Reject an invocation with no arguments
    # Non-zero exit code
    assert (
        result.returncode != 0
    ), "CLI should exit with non-zero code when no arguments provided"

    # Diagnostic message in stderr containing "usage:"
    assert "usage:" in result.stderr.lower(), "stderr should contain usage message"


def test_processing_story_004_s003_cli_malformed_input_reports_format_error(
    tmp_path,
):
    import subprocess  # nosec B404
    import sys

    # GIVEN
    # CLI with valid argument syntax (both paths present)
    # but input file has wrong line count (not a multiple of 4)
    malformed_input = tmp_path / "malformed.txt"
    # Create file with 5 lines (not a multiple of 4)
    malformed_input.write_text(
        " _  _  _  _  _  _  _  _  _ \n"
        "| || || || || || || || || |\n"
        "|_||_||_||_||_||_||_||_||_|\n"
        "\n"
        "some extra line\n"  # 5th line - causes format error
    )
    output_file = tmp_path / "output.txt"

    # WHEN
    # Run CLI with valid arguments but malformed input file
    result = subprocess.run(  # nosec B603, B607
        [sys.executable, "-m", "src.cli", str(malformed_input), str(output_file)],
        capture_output=True,
        text=True,
        check=False,
    )

    # THEN
    # PROCESSING-STORY-004-S003: Format error diagnostic, not argument error
    # Non-zero exit code
    assert result.returncode != 0, "CLI should exit with non-zero code for format error"

    # Clear format error diagnostic on stderr
    # Should NOT contain usage message (argument parsing problem)
    assert (
        "usage:" not in result.stderr.lower()
    ), "stderr should not show usage for format error"

    # Should NOT contain traceback
    assert "Traceback" not in result.stderr, "stderr should not contain traceback"

    # Should contain format-related diagnostic
    # PROCESSING-BE-004.2-S001: Report line count error with total and expected count
    assert "5" in result.stderr, "stderr should include actual line count (5)"
    assert (
        "multiple of four" in result.stderr.lower()
    ), "stderr should mention required constraint"

    # No output file is created (fail-fast prevents output generation)
    assert (
        not output_file.exists()
    ), "Output file should not be created for malformed input"


def test_processing_be_005_1_s002_cli_missing_argument():
    import subprocess  # nosec B404
    import sys

    # GIVEN
    # A CLI invocation with only one required argument (missing output_path)
    # WHEN
    # Run CLI via subprocess with only one argument
    result = subprocess.run(  # nosec B603, B607
        [sys.executable, "-m", "src.cli", "/tmp/input.txt"],  # nosec B108
        capture_output=True,
        text=True,
        check=False,
    )

    # THEN
    # PROCESSING-STORY-005-S004: Missing required argument → diagnostic + non-zero exit
    # PROCESSING-BE-005.1-S002: Reject invocation with no/missing arguments
    # Non-zero exit code
    assert (
        result.returncode != 0
    ), "CLI should exit with non-zero code when a required argument is missing"

    # Diagnostic message identifies the missing argument in stderr
    # argparse reports: "the following arguments are required: output_path"
    assert "usage:" in result.stderr.lower(), "stderr should contain usage message"
    assert (
        "output_path" in result.stderr.lower()
    ), "stderr should identify the missing argument"


def test_processing_infra_003_3_s002_output_file_write_failure_reports_diagnostic(
    tmp_path,
):
    import subprocess  # nosec B404
    import sys

    # GIVEN
    # Valid input file with well-formed account entries
    input_file = tmp_path / "input.txt"
    input_file.write_text(
        " _  _  _  _  _  _  _  _  _ \n"
        "| || || || || || || || || |\n"
        "|_||_||_||_||_||_||_||_||_|\n"
        "\n"
    )
    # Output path with nonexistent parent directory
    output_file = tmp_path / "nonexistent_dir" / "output.txt"

    # WHEN
    # Run CLI with valid input but unwritable output path
    result = subprocess.run(  # nosec B603, B607
        [sys.executable, "-m", "src.cli", str(input_file), str(output_file)],
        capture_output=True,
        text=True,
        check=False,
    )

    # THEN
    # PROCESSING-INFRA-003.3-S002: Diagnostic on stderr, non-zero exit
    assert (
        result.returncode != 0
    ), "CLI should exit with non-zero code on output write failure"

    # Clear diagnostic identifying output file path
    assert (
        str(output_file) in result.stderr
    ), "stderr should identify the output file path"

    # No traceback in stderr
    assert "Traceback" not in result.stderr, "stderr should not contain traceback"

    # No output file created
    assert (
        not output_file.exists()
    ), "Output file should not be created on write failure"


def test_processing_be_005_2_s002_pipeline_failure_propagates_non_zero_exit_code(
    tmp_path,
):
    import subprocess  # nosec B404
    import sys

    # GIVEN
    # CLI invoked with valid argument syntax (both arguments present)
    # but input file does not exist
    missing_input = tmp_path / "nonexistent_input.txt"
    output_file = tmp_path / "output.txt"

    # WHEN
    # Run CLI via subprocess with valid argument syntax but non-existent input file
    result = subprocess.run(  # nosec B603
        [
            sys.executable,
            "-m",
            "src.cli",
            str(missing_input),
            str(output_file),
        ],
        capture_output=True,
        text=True,
        check=False,
    )

    # THEN
    # PROCESSING-BE-005.2-S002: Pipeline failure exits with non-zero code
    # The Processor's FileNotFoundError should propagate through the CLI
    # Non-zero exit code confirms error propagation from Processor to shell
    assert (
        result.returncode != 0
    ), "CLI should exit with non-zero code when input file does not exist"

    # PROCESSING-BE-001.1-S002: Clear diagnostic identifying missing file
    assert (
        str(missing_input) in result.stderr
    ), "stderr should identify the missing input file path"

    # No traceback in stderr (clean error handling)
    assert (
        "Traceback" not in result.stderr
    ), "stderr should not contain traceback for missing file error"

    # No output file created when input file is missing
    assert (
        not output_file.exists()
    ), "Output file should not be created when input file does not exist"


def test_processing_infra_005_2_s004_docker_volume_mounts_execute_cli_end_to_end(
    tmp_path,
):
    import shutil
    import subprocess  # nosec B404

    # Skip this test when Docker CLI is not available (inside Docker container)
    if shutil.which("docker") is None:
        import pytest

        pytest.skip("Docker CLI not available")

    # GIVEN
    # A fresh repository clone scenario with portable host directories
    # No host Python packages required; Docker image provides Python 3.12
    input_dir = tmp_path / "data"
    input_dir.mkdir()
    output_dir = tmp_path / "results"
    output_dir.mkdir()

    # Create portable input file at known relative path
    # Simulates: repository/data/input.txt mounted to /app/data/input.txt
    input_file_host = input_dir / "input.txt"
    input_file_host.write_text(
        # Entry 1: 000000000 -> VALID (checksum passes)
        " _  _  _  _  _  _  _  _  _ \n"
        "| || || || || || || || || |\n"
        "|_||_||_||_||_||_||_||_||_|\n"
        "\n"
        # Entry 2: 000000001 -> ERR (checksum fails, sum=1)
        " _  _  _  _  _  _  _  _    \n"
        "| || || || || || || || |  |\n"
        "|_||_||_||_||_||_||_||_|  |\n"
        "\n"
        # Entry 3: 00000000? -> ILL (last digit unrecognised)
        " _  _  _  _  _  _  _  _  _ \n"
        "| || || || || || || || || |\n"
        "|_||_||_||_||_||_||_||_|  |\n"
        "\n"
    )

    # Container paths (fixed paths inside Docker container, matching WORKDIR /app)
    # Volume mount maps: host_dir:/app/data and host_dir:/app/results
    input_file_container = "/app/data/input.txt"
    output_file_container = "/app/results/output.txt"

    # WHEN
    # Execute CLI inside Docker with volume mounts
    # -v mounts host directories to fixed container paths
    result = subprocess.run(  # nosec B603, B607
        [
            "docker",
            "run",
            "--rm",
            "-v",
            f"{input_dir}:/app/data",
            "-v",
            f"{output_dir}:/app/results",
            "kata-tests",
            "python",
            "-m",
            "src.cli",
            input_file_container,
            output_file_container,
        ],
        capture_output=True,
        text=True,
        check=False,
    )

    # THEN
    # PROCESSING-INFRA-005.2-S004: Docker CLI execution with volume mounts
    # CLI executes inside Docker, produces expected output with correct annotations
    # Exits with code 0, output persists on host
    assert result.returncode == 0, (
        f"CLI should exit with code 0, got {result.returncode}. "
        f"stderr: {result.stderr}. stdout: {result.stdout}"
    )

    # Output file remains accessible on host at the mounted output path
    # No machine-specific configuration required; portable volume mounts work
    output_file_host = output_dir / "output.txt"
    assert (
        output_file_host.exists()
    ), "Output file should exist on host at mounted path after container exit"

    # Verify generated output file contains correct annotations
    output_lines = output_file_host.read_text().splitlines()

    # Entry 1: 000000000 -> VALID (no annotation)
    assert output_lines[0] == "000000000", "Entry 1 should be VALID"

    # Entry 2: 000000001 -> ERR (checksum=1, not 0)
    assert output_lines[1] == "000000001 ERR", "Entry 2 should be ERR"

    # Entry 3: 00000000? -> ILL (placeholder present, checksum skipped)
    assert output_lines[2] == "00000000? ILL", "Entry 3 should be ILL"


def test_processing_infra_003_2_s003_no_result_data_persists_between_cli_invocations(
    tmp_path,
):
    import subprocess  # nosec B404
    import sys

    # GIVEN
    # Two different valid input files with verified OCR glyph patterns
    # from existing tests
    # First input: account 000000000 (VALID)
    # Based on test_parsing_be_001_1_s002_given_complete_entry_with_nine_zeros
    input_file_1 = tmp_path / "input1.txt"
    input_file_1.write_text(
        " _  _  _  _  _  _  _  _  _ \n"
        "| || || || || || || || || |\n"
        "|_||_||_||_||_||_||_||_||_|\n"
        "\n"
    )
    output_file_1 = tmp_path / "output1.txt"

    # Second input: account 123456789 (VALID)
    # Based on test_parsing_be_001_1_s002_given_complete_entry_with_123456789
    input_file_2 = tmp_path / "input2.txt"
    input_file_2.write_text(
        "    _  _     _  _  _  _  _ \n"
        "  | _| _||_||_ |_   ||_||_|\n"
        "  ||_  _|  | _||_|  ||_| _|\n"
        "\n"
    )
    output_file_2 = tmp_path / "output2.txt"

    # WHEN
    # First invocation with first input file
    result1 = subprocess.run(  # nosec B603, B607
        [sys.executable, "-m", "src.cli", str(input_file_1), str(output_file_1)],
        capture_output=True,
        text=True,
        check=False,
    )

    # THEN first output
    assert result1.returncode == 0, "First invocation should succeed"
    assert output_file_1.exists(), "First output file should be created"
    assert output_file_1.read_text().splitlines() == ["000000000"]

    # WHEN
    # Second invocation with second input file
    result2 = subprocess.run(  # nosec B603, B607
        [sys.executable, "-m", "src.cli", str(input_file_2), str(output_file_2)],
        capture_output=True,
        text=True,
        check=False,
    )

    # THEN second output
    assert result2.returncode == 0, "Second invocation should succeed"
    assert output_file_2.exists(), "Second output file should be created"
    assert output_file_2.read_text().splitlines() == ["123456789"]

    assert output_file_1.read_text().splitlines() == ["000000000"]
