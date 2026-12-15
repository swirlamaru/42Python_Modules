def ft_count_harvest_recursive(days: int = 0, day: int = 0) -> None:
    if day == 0:
        days = int(input("Days until harvest: "))
        day = 1
    if day < days:
        print(f"Day {day}")
        day += 1
        ft_count_harvest_recursive(days, day)
    else:
        print(f"Day {day}")
        print("Harvest time!")
