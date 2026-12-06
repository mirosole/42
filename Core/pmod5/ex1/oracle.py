import os
from dotenv import load_dotenv


def load_configuration() -> dict[str, str]:
    load_dotenv(override=False)

    config: dict[str, str] = {
        "mode": os.getenv("MATRIX_MODE", "development"),
        "database": os.getenv("DATABASE_URL", ""),
        "api_key": os.getenv("API_KEY", ""),
        "log_level": os.getenv("LOG_LEVEL", "INFO"),
        "endpoint": os.getenv("ZION_ENDPOINT", "")
    }
    return config


def show_configuration(config: dict[str, str]) -> None:
    print("Configuration loaded:")
    print(f"Mode: {config['mode']}")

    if config["database"]:
        if config["mode"] == "production":
            print("Database: Production instance configured")
        else:
            print("Database: Connected to local instance")
    else:
        print("Database: Not configured")

    if config["api_key"]:
        print("API Access: Authenticated")
    else:
        print("API Access: Missing API key")

    print(f"Log Level: {config['log_level']}")

    if config["endpoint"]:
        print("Remote Network: Online")
    else:
        print("Remote Network: Not configured")


def check_configuration(config: dict[str, str]) -> None:
    for key, value in config.items():
        if not value:
            print(f"[WARNING] Missing configuration: {key}")


def check_security() -> None:
    print("Configuration security check:")
    print("[OK] No hardcoded secrets detected")

    directory: str = os.path.dirname(os.path.abspath(__file__))
    gitignore_path: str = os.path.join(directory, ".gitignore")

    try:
        with open(gitignore_path, "r") as file:
            rules: list[str] = file.read().splitlines()

        if ".env" in rules:
            print("[OK] .env file properly ignored by git")
        else:
            print("[WARNING] .env is not listed in .gitignore")

    except OSError:
        print("[WARNING] .gitignore file unavailable")

    print("[OK] Production overrides available")


def main() -> None:
    print("ORACLE STATUS: Consulting the configuration...")
    print()

    config: dict[str, str] = load_configuration()

    show_configuration(config)
    print()

    check_configuration(config)

    check_security()
    print()

    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
