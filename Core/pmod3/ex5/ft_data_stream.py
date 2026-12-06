import random
import typing


def gen_event() -> typing.Generator[
    tuple[str, str], None, None
]:
    players: list[str] = ["alice", "bob", "charlie", "dylan"]

    actions: list[str] = [
        "run", "eat", "sleep", "grab", "move",
        "climb", "swim", "use", "release"
    ]

    while True:
        player = random.choice(players)
        action = random.choice(actions)
        pair: tuple[str, str] = (player, action)
        yield pair


def consume_event(
    events: list[tuple[str, str]]
) -> typing.Generator[tuple[str, str], None, None]:
    while events:
        action_del = events.pop(random.randint(0, len(events) - 1))
        yield action_del


def main() -> None:
    print("=== Game Data Stream Processor ===")
    events = gen_event()
    for i in range(1000):
        name, action = next(events)
        print(f"Event {i}: Player {name} did action {action}")
    event_list: list[tuple[str, str]] = []
    for i in range(10):
        event_list.append(next(events))
    print(f"Built list of 10 events: {event_list}")
    for event in consume_event(event_list):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {event_list}")


if __name__ == "__main__":
    main()
