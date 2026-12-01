"""CLI entry point for BankOCR application.

Accepts input and output file paths as command-line arguments
and delegates processing to the Processor.
"""

from src.processor import process_entries


def main():
    """Parse command-line arguments and invoke the Processor."""
    import argparse
    import sys

    parser = argparse.ArgumentParser(
        prog="bankocr",
        description=(
            "Process ASCII bank account numbers " "and validate using mod-11 checksum"
        ),
    )
    parser.add_argument(
        "input_path",
        help="Path to input file containing account entries",
    )
    parser.add_argument(
        "output_path",
        help="Path to output file for validation results",
    )

    args = parser.parse_args()

    try:
        process_entries(args.input_path, args.output_path)
    except ValueError as e:
        # Format error: print diagnostic to stderr without traceback
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except FileNotFoundError as e:
        # Missing input file: print diagnostic to stderr without traceback
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
