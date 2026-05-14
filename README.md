# line-ending-converter

A small CLI that converts the line endings of a file in place.

## Usage

```
uv run main.py <input_file> <LF|CRLF>
```

- `<input_file>`: path to the file to convert. The file is overwritten in place.
- `<LF|CRLF>`: target line ending (case-insensitive).

## Behavior

- The file is read and written as raw bytes, so binary-safe.
- All existing line endings (`\r\n`, lone `\r`, lone `\n`) are normalized to the chosen target. Mixed-ending files end up consistent.

## Examples

Convert to CRLF (Windows-style):

```
uv run main.py notes.txt CRLF
```

Convert to LF (Unix-style):

```
uv run main.py notes.txt LF
```

## Exit codes

| Code | Meaning                                                    |
|------|------------------------------------------------------------|
| 0    | Conversion succeeded.                                      |
| 1    | Input file does not exist.                                 |
| 2    | Invalid CLI arguments (missing args or unknown ending).    |

## Requirements

- Python 3.14+
- [uv](https://docs.astral.sh/uv/)

## License

Released under the MIT License. See [LICENSE](LICENSE) for details.
