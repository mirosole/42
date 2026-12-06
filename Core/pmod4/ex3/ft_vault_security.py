def secure_archive(
    filename: str,
    mode: str = "r",
    content: str = ""
) -> tuple[bool, str]:
    try:
        if mode == "r":
            with open(filename, "r") as file:
                return True, file.read()

        if mode == "w":
            with open(filename, "w") as file:
                file.write(content)
            return True, "Content successfully written to file"

        return False, "Invalid operation mode"

    except (OSError, ValueError) as e:
        return False, str(e)


def main() -> None:
    print("=== Cyber Archives Security ===")

    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))

    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd"))

    print("\nUsing 'secure_archive' to read from a regular file:")
    result: tuple[bool, str] = secure_archive("ancient_fragment.txt")
    print(result)

    if result[0]:
        print(
            "\nUsing 'secure_archive' to write previous "
            "content to a new file:"
        )
        print(secure_archive("new_fragment.txt", "w", result[1]))


if __name__ == "__main__":
    main()
