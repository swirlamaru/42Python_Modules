def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    seed_type = seed_type.capitalize()
    match (unit):
        case "packets":
            print(f"{seed_type} seeds: {quantity} packets available")
            pass
        case "grams":
            print(f"{seed_type} seeds: {quantity} grams total")
            pass
        case "area":
            print(f"{seed_type} seeds: covers {quantity} square meters")
            pass
        case _:
            print("Unknown unit type")
            return
