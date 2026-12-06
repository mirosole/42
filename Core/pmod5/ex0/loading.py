import importlib


def check_dependency(name: str, description: str) -> bool:
    try:
        module = importlib.import_module(name)
        version: str = module.__version__
        print(f"[OK] {name} ({version}) - {description}")
        return True
    except ImportError:
        print(f"[MISSING] {name}")
        return False


def show_installation_instructions() -> None:
    print("To install missing reagents:")
    print("pip install -r ex0/requirements.txt")
    print("cd ex0 && poetry install")


def show_dependency_management() -> None:
    print("pip vs Poetry:")
    print("  requirements.txt declares what to install;")
    print("  pip resolves it at install time.")
    print("  pyproject.toml declares the same constraints,")
    print("  and Poetry pins the resolved versions in")
    print("  poetry.lock so every install is identical.")


def main() -> None:
    print("REAGENT STATUS: Loading reagents...")
    print()
    print("Checking dependencies:")
    print()

    pandas_ready: bool = check_dependency(
        "pandas", "Data manipulation ready"
    )
    numpy_ready: bool = check_dependency(
        "numpy", "Numerical computation ready"
    )

    print()
    show_dependency_management()
    print()

    if pandas_ready and numpy_ready:
        print("All reagents present and accounted for.")
    else:
        print("Some reagents are missing.")
        show_installation_instructions()


if __name__ == "__main__":
    main()
