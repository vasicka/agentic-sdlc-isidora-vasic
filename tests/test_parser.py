def test_parsing_be_001_1_s001_recognise_zero():
    from src.parser import recognise_digit

    # GIVEN
    glyph = (" _ ", "| |", "|_|")

    # WHEN
    result = recognise_digit(glyph)

    # THEN
    assert result == "0"


def test_parsing_be_001_1_s001_given_one_glyph_when_recognised_then_returns_one():
    from src.parser import recognise_digit

    # GIVEN
    glyph = ("   ", "  |", "  |")

    # WHEN
    result = recognise_digit(glyph)

    # THEN
    assert result == "1"


def test_parsing_be_001_1_s001_given_two_glyph_when_recognised_then_returns_two():
    from src.parser import recognise_digit

    # GIVEN
    glyph = (" _ ", " _|", "|_ ")

    # WHEN
    result = recognise_digit(glyph)

    # THEN
    assert result == "2"


def test_parsing_be_001_1_s001_given_three_glyph_when_recognised_then_returns_three():
    from src.parser import recognise_digit

    # GIVEN
    glyph = (" _ ", " _|", " _|")

    # WHEN
    result = recognise_digit(glyph)

    # THEN
    assert result == "3"


def test_parsing_be_001_1_s001_given_four_glyph_when_recognised_then_returns_four():
    from src.parser import recognise_digit

    # GIVEN
    glyph = ("   ", "|_|", "  |")

    # WHEN
    result = recognise_digit(glyph)

    # THEN
    assert result == "4"


def test_parsing_be_001_1_s001_given_five_glyph_when_recognised_then_returns_five():
    from src.parser import recognise_digit

    # GIVEN
    glyph = (" _ ", "|_ ", " _|")

    # WHEN
    result = recognise_digit(glyph)

    # THEN
    assert result == "5"


def test_parsing_be_001_1_s001_given_six_glyph_when_recognised_then_returns_six():
    from src.parser import recognise_digit

    # GIVEN
    glyph = (" _ ", "|_ ", "|_|")

    # WHEN
    result = recognise_digit(glyph)

    # THEN
    assert result == "6"


def test_parsing_be_001_1_s001_given_seven_glyph_when_recognised_then_returns_seven():
    from src.parser import recognise_digit

    # GIVEN
    glyph = (" _ ", "  |", "  |")

    # WHEN
    result = recognise_digit(glyph)

    # THEN
    assert result == "7"


def test_parsing_be_001_1_s001_given_eight_glyph_when_recognised_then_returns_eight():
    from src.parser import recognise_digit

    # GIVEN
    glyph = (" _ ", "|_|", "|_|")

    # WHEN
    result = recognise_digit(glyph)

    # THEN
    assert result == "8"


def test_parsing_be_001_1_s001_given_nine_glyph_when_recognised_then_returns_nine():
    from src.parser import recognise_digit

    # GIVEN
    glyph = (" _ ", "|_|", " _|")

    # WHEN
    result = recognise_digit(glyph)

    # THEN
    assert result == "9"


def test_parsing_be_001_1_s002_given_complete_entry_with_nine_zeros():
    from src.parser import parse_entry

    # GIVEN
    # A four-line entry with nine zeros
    entry = (
        " _  _  _  _  _  _  _  _  _ ",
        "| || || || || || || || || |",
        "|_||_||_||_||_||_||_||_||_|",
        "",
    )

    # WHEN
    result = parse_entry(entry)

    # THEN
    assert result == "000000000"


def test_parsing_be_001_1_s002_given_complete_entry_with_123456789():
    from src.parser import parse_entry

    # GIVEN
    # A four-line entry with digits 123456789
    # Based on BankOCR kata examples
    entry = (
        "    _  _     _  _  _  _  _ ",
        "  | _| _||_||_ |_   ||_||_|",
        "  ||_  _|  | _||_|  ||_| _|",
        "",
    )

    # WHEN
    result = parse_entry(entry)

    # THEN
    assert result == "123456789"


def test_parsing_be_001_1_s003_given_entry_with_leading_zero_preserves_leading_zeros():
    from src.parser import parse_entry

    # GIVEN
    # A four-line entry representing account number 012345678
    # First digit is zero (leading zero), then 12345678
    entry = (
        " _     _  _     _  _  _  _ ",
        "| |  | _| _||_||_ |_   ||_|",
        "|_|  ||_  _|  | _||_|  ||_|",
        "",
    )

    # WHEN
    result = parse_entry(entry)

    # THEN
    assert result == "012345678"


def test_parsing_infra_002_1_s001_single_unrecognised_glyph_placeholder():
    from src.parser import parse_entry

    # GIVEN
    # Original valid entry for 123456789
    entry = (
        "    _  _     _  _  _  _  _ ",
        "  | _| _||_||_ |_   ||_||_|",
        "  ||_  _|  | _||_|  ||_| _|",
        "",
    )
    # Replace positions 12:15 with "   " (3 spaces) to make position 4 (d5) unrecognised
    row1 = entry[0][:12] + "   " + entry[0][15:]
    row2 = entry[1][:12] + "   " + entry[1][15:]
    row3 = entry[2][:12] + "   " + entry[2][15:]
    entry_modified = (row1, row2, row3, "")

    # Verify each of the first three rows has 27 characters
    assert len(row1) == 27
    assert len(row2) == 27
    assert len(row3) == 27

    # WHEN
    result = parse_entry(entry_modified)

    # THEN
    # Position 4 (0-indexed) should be "?" (unrecognised)
    # Expected: "1234?6789"
    assert result == "1234?6789"


def test_parsing_infra_002_1_s002_all_glyphs_unrecognised_returns_nine_placeholders():
    from src.parser import parse_entry

    # GIVEN
    # All nine glyph positions contain unrecognised patterns (3 spaces each)
    entry = (
        "                           ",
        "                           ",
        "                           ",
        "",
    )

    # WHEN
    result = parse_entry(entry)

    # THEN
    assert result == "?????????"
    assert len(result) == 9


def test_parsing_infra_002_1_s002_multiple_unrecognised_glyphs_returns_nine_chars():
    from src.parser import parse_entry

    # GIVEN
    # Original valid entry for 123456789 (verified in existing test)
    entry = (
        "    _  _     _  _  _  _  _ ",
        "  | _| _||_||_ |_   ||_||_|",
        "  ||_  _|  | _||_|  ||_| _|",
        "",
    )
    # Replace positions 0:3, 12:15, 24:27 with 3 spaces each
    # to make glyphs at indices 0, 4, 8 unrecognised
    row1 = "   " + entry[0][3:12] + "   " + entry[0][15:24] + "   "
    row2 = "   " + entry[1][3:12] + "   " + entry[1][15:24] + "   "
    row3 = "   " + entry[2][3:12] + "   " + entry[2][15:24] + "   "
    entry_modified = (row1, row2, row3, "")

    # Verify each row has exactly 27 characters
    assert len(row1) == 27
    assert len(row2) == 27
    assert len(row3) == 27

    # WHEN
    result = parse_entry(entry_modified)

    # THEN
    assert result == "?234?678?"
    assert len(result) == 9
