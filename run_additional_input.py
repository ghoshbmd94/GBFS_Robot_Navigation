"""Run additional GBFS test cases without changing PS07_GBFS.py."""

import sys
from pathlib import Path

from PS07_GBFS import InputFormatError, parse_input, solve_cases, write_output


def main() -> int:
    folder = Path(__file__).resolve().parent
    input_file = folder / "additional_inputPS07.txt"
    output_file = folder / "additional_outputPS07.txt"

    try:
        cases = parse_input(input_file)
        results = solve_cases(cases)
        write_output(results, output_file)
    except (InputFormatError, ValueError, OSError) as exc:
        print("Error: {}".format(exc), file=sys.stderr)
        return 1

    print("Processed {} test case(s).".format(len(results)))
    print("Output saved to {}.".format(output_file.name))
    return 0


if __name__ == "__main__":
    sys.exit(main())
