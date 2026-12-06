import random


def main() -> None:
    print("=== Game Data Alchemist ===")

    names: list[str] = [
        "Alice", "bob", "Charlie", "dylan",
        "Emma", "Gregory", "john", "kevin", "Liam"
    ]
    capitalized: list[str] = [name.capitalize() for name in names]
    already_capitalized: list[str] = [
        name for name in names if name[0].isupper()
    ]
    pairs: dict[str, int] = {
        name: random.randint(1, 100) for name in capitalized
    }
    average: float = sum(pairs.values()) / len(pairs)
    high_scores: dict[str, int] = {
        name: pairs[name] for name in pairs if pairs[name] > average
    }
    print(f"Initial list of players: {names}")
    print(f"New list with all names capitalized: {capitalized}")
    print(f"New list of capitalized names only: {already_capitalized}")
    print(f"Score dict: {pairs}")
    print(f"Score average is {round(average, 2)}")
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    main()
