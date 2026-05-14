import argparse
import sys
from pathlib import Path

NEWLINES = {"LF": b"\n", "CRLF": b"\r\n"}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Convert line endings of a file in place.",
    )
    parser.add_argument(
        "input_file",
        type=Path,
        help="File to convert in place.",
    )
    parser.add_argument(
        "ending",
        type=str.upper,
        choices=list(NEWLINES),
        help="Target line ending.",
    )
    args = parser.parse_args()

    if not args.input_file.is_file():
        print(f"File not found: {args.input_file}", file=sys.stderr)
        return 1
  
    target = NEWLINES[args.ending]
    data = args.input_file.read_bytes()
    normalized = data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    if target == b"\r\n":
        normalized = normalized.replace(b"\n", b"\r\n")
    args.input_file.write_bytes(normalized)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
