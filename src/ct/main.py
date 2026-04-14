import argparse
import sys
import tiktoken


def main():
    parser = argparse.ArgumentParser(
        prog="ct",
        description="Count tokens in a file (cl100k_base encoding).",
        epilog="Example: ct README.md",
    )
    parser.add_argument("file", nargs="?", help="path to file")
    args = parser.parse_args()

    if args.file is None:
        parser.print_help()
        sys.exit(0)

    path = args.file

    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Error: file not found: {path}", file=sys.stderr)
        sys.exit(1)
    except OSError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    enc = tiktoken.get_encoding("cl100k_base")
    tokens = enc.encode(text)
    print(len(tokens))
