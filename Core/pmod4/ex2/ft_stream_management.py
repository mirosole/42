import sys
import typing


def transform_data(content: str) -> str:
    lines: list[str] = content.splitlines()
    lines = [line + "#" for line in lines]
    result: str = "\n".join(lines)

    if content.endswith("\n"):
        result += "\n"

    return result


def save_data(filename: str, content: str) -> None:
    file: typing.IO[str] = open(filename, "w")
    try:
        file.write(content)
    finally:
        file.close()


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return

    filename: str = sys.argv[1]

    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")

    try:
        file: typing.IO[str] = open(filename, "r")
        try:
            content: str = file.read()
        finally:
            file.close()
    except (OSError, ValueError) as e:
        sys.stderr.write(
            f"[STDERR] Error opening file '{filename}': {e}\n"
        )
        return

    print("---")
    print(content, end="" if content.endswith("\n") else "\n")
    print("---")
    print(f"File '{filename}' closed.")

    transformed: str = transform_data(content)

    print("\nTransform data:")
    print("---")
    print(transformed, end="" if transformed.endswith("\n") else "\n")
    print("---")

    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()

    try:
        new_filename: str = sys.stdin.readline().rstrip("\n")
    except (OSError, ValueError) as e:
        sys.stderr.write(f"[STDERR] Input error: {e}\n")
        return

    if not new_filename:
        print("Not saving data.")
        return

    print(f"Saving data to '{new_filename}'")

    try:
        save_data(new_filename, transformed)
        print(f"Data saved in file '{new_filename}'.")
    except (OSError, ValueError) as e:
        sys.stderr.write(
            f"[STDERR] Error opening file '{new_filename}': {e}\n"
        )
        print("Data not saved.")


if __name__ == "__main__":
    main()
