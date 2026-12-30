import random


def gen_player_achievements() -> list[str]:
    achievements = [
        "Crafting Genius",
        "World Savior",
        "Master Explorer",
        "Collector Supreme",
        "Untouchable",
        "Boss Slayer",
        "Strategist",
        "Speed Runner",
        "Survivor",
        "Treasure Hunter",
        "First Steps",
        "Sharp Mind",
    ]
    return achievements


def show_player_achievements(achievements: set[str]) -> None:
    print("{", end="")
    i = 0
    for achieve in achievements:
        print(f"'{achieve}'", end="")
        if (len(achievements) > 1 and i != len(achievements) - 1):
            print(", ", end="")
        i += 1
    print("}")


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    achievements = gen_player_achievements()
    players = ["Alice", "Bob", "Charlie", "Dylan"]
    player_i = 1
    for player in players:
        sample = random.sample(achievements, random.randint(3, 8))
        print(f"Player {player}: ", end="")
        match (player_i):
            case 1:
                plyr_a = set(sample)
                show_player_achievements(plyr_a)
                pass
            case 2:
                plyr_b = set(sample)
                show_player_achievements(plyr_b)
                pass
            case 3:
                plyr_c = set(sample)
                show_player_achievements(plyr_c)
                pass
            case 4:
                plyr_d = set(sample)
                show_player_achievements(plyr_d)
                pass
        player_i += 1

    all_distinct = plyr_a.union(plyr_b).union(plyr_c).union(plyr_d)
    print("\nAll distinct achievements: ", end="")
    print("{", end="")
    for achieve in all_distinct:
        print(f"'{achieve}', ", end="")
    print("}\n")

    c = plyr_a.intersection(plyr_b).intersection(plyr_c).intersection(plyr_d)
    print("Common achievements: {", end="")
    i = 0
    for achieve in c:
        print(f"'{achieve}'", end="")
        if (len(c) > 1 and i != len(c) - 1):
            print(", ", end="")
        i += 1
    print("}\n")

    others = plyr_b.union(plyr_c).union(plyr_d)
    print(f"Only {players[0]} has: {plyr_a.difference(others)}")
    others = plyr_c.union(plyr_d).union(plyr_a)
    print(f"Only {players[1]} has: {plyr_b.difference(others)}")
    others = plyr_d.union(plyr_a).union(plyr_b)
    print(f"Only {players[2]} has: {plyr_c.difference(others)}")
    others = plyr_a.union(plyr_b).union(plyr_c)
    print(f"Only {players[3]} has: {plyr_d.difference(others)}\n")

    all_possible = set(achievements)
    missing_plyr_a = all_possible.difference(plyr_a)
    print("Alice is missing: ", end="")
    show_player_achievements(missing_plyr_a)
    print("Bob is missing: ", end="")
    missing_plyr_b = all_possible.difference(plyr_b)
    show_player_achievements(missing_plyr_b)
    print("Charlie is missing: ", end="")
    missing_plyr_c = all_possible.difference(plyr_c)
    show_player_achievements(missing_plyr_c)
    print("Dylan is missing: ", end="")
    missing_plyr_d = all_possible.difference(plyr_d)
    show_player_achievements(missing_plyr_d)
