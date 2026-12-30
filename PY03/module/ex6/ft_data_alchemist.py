import random


def display_list(players: list[str]) -> None:
    i = 0
    for player in players:
        print(f"'{player}'", end="")
        if (len(players) > 1 and i != len(players) - 1):
            print(", ", end="")
        i += 1
    print("]")


def display_dict(scores: dict[str, int]) -> None:
    print("{", end="")
    i = 0
    for name in scores:
        print(f"'{name}': {scores[name]}", end="")
        if (len(scores) > 1 and i != len(scores) - 1):
            print(", ", end="")
        i += 1
    print("}")


if __name__ == "__main__":
    print("=== Game Data Alchemist ===\n")
    initial_list = [
        'Alice',
        'bob',
        'Charlie',
        'dylan',
        'Emma',
        'Gregory',
        'john',
        'kevin',
        'Liam'
    ]
    print("Initial list of players: [", end="")
    display_list(initial_list)

    all_cap_list = [p.capitalize() for p in initial_list]
    print("New list with all name capitalized: [", end="")
    display_list(all_cap_list)

    capitalized_list = [
        p for p in initial_list if p == p.capitalize()
    ]
    print("New list of capitalized names only: [", end="")
    display_list(capitalized_list)

    scores_dict = {name: random.randint(1, 1000) for name in all_cap_list}
    print("\nScore dict: ", end="")
    display_dict(scores_dict)

    average = sum(scores_dict.values()) / len(scores_dict)
    print(f"Score average is {round(average, 2)}")
    high_dict = {
        name: scores_dict[name] for name in scores_dict
        if scores_dict[name] > average
    }
    print("High scores: ", end="")
    display_dict(high_dict)
