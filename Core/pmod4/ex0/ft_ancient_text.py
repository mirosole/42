import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    filename: str = sys.argv[1]
    file: typing.IO[str] | None = None

    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{filename}'")

    try:
        file = open(filename, "r")
        try:
            content: str = file.read()
            print("---")
            print(content, end="" if content.endswith("\n") else "\n")
            print("---")
        finally:
            file.close()

        print(f"File '{filename}' closed.")

    except (OSError, ValueError) as e:
        print(f"Error opening file '{filename}': {e}")


if __name__ == "__main__":
    main()
