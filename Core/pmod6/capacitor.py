from ex3 import TransformCreatureFactory
from ex3.creature import Creature
from ex3.capability import TransformCapability


def test_capability(creature: Creature) -> None:
    if not isinstance(creature, TransformCapability):
        raise TypeError("Creature cannot transform")

    print(creature.describe())
    print(creature.attack())
    print(creature.transform())
    print(creature.attack())
    print(creature.revert())


def main() -> None:
    factory = TransformCreatureFactory()

    print("Testing Creature with transform capability")

    print(" base:")
    test_capability(factory.create_base())

    print(" evolved:")
    test_capability(factory.create_evolved())


if __name__ == "__main__":
    main()
