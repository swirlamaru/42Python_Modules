import typing
import random


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    players = ["bob", "alice", "charlie", "dylan"]
    actions = ["yawn", "doom-scroll", "sleep", "work"]
    while True:
        player = random.choice(players)
        action = random.choice(actions)
        yield (player, action)


def consume_event(events: list[tuple[str, str]]) -> typing.Generator[
        tuple[str, str], None, None]:
    while len(events) > 0:
        index = random.randrange(len(events))
        event = events[index]
        del events[index]
        yield event


def display_events(events: list[tuple[str, str]]) -> None:
    i = 0
    for event in events:
        print(f"('{event[0]}', '{event[1]}')", end="")
        if (len(events) > 1 and i != len(events) - 1):
            print(", ", end="")
        i += 1
    print("]")


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    gen = gen_event()
    for i in range(1000):
        event = next(gen)
        print(f"Event {i}: Player {event[0]} did action {event[1]}")

    events = [next(gen) for _ in range(10)]
    print("Built list of 10 events: [", end="")
    display_events(events)
    for event in consume_event(events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {events}")
