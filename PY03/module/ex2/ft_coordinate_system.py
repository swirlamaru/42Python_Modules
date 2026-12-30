import math


def get_dist(a: tuple[float, float, float],
             b: tuple[float, float, float]) -> float:
    try:
        dist = math.sqrt(((b[0]-a[0])**2)+((b[1]-a[1])**2)+((b[2]-a[2])**2))
        return dist
    except ValueError:
        print("Error occured during getting the distance.")
        return 0.0


def get_player_pos() -> tuple[float, float, float]:
    print("Please enter the coordinates of the player as floats ", end="")
    pos_a: tuple[float, float, float] | None = None
    while (pos_a is None):
        pos_a = read_coords()
    print(f"Got a first tuple: {pos_a}")
    print(f"It includes: X={pos_a[0]}, Y={pos_a[1]}, Z={pos_a[2]}")
    dist_to_center = round(get_dist(pos_a, (0, 0, 0)), 4)
    print(f"Distance to center: {dist_to_center}\n")
    return pos_a


def read_coords() -> tuple[float, float, float] | None:
    try:
        coords = parse_coords(input("format -> \"x,y,z\": "))
        return coords
    except ValueError:
        print("Invalid syntax")
    return None


def parse_coords(raw: str) -> tuple[float, float, float] | None:
    if (raw == ""):
        raise ValueError("")
    xyz: list[float] = []
    for string in raw.split(","):
        try:
            xyz.append(float(string.strip()))
        except ValueError:
            print("Invalid syntax")
    if (len(xyz) == 3):
        return (xyz[0], xyz[1], xyz[2])
    else:
        print("you didn't entered three float.")
    return None


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    pos_a = get_player_pos()
    pos_b: tuple[float, float, float] | None = None
    while (pos_b is None):
        print("\nEnter new coordinates as floats ", end="")
        pos_b = read_coords()
    print("Distance between the 2 sets of coordinates: ", end="")
    print(round(get_dist(pos_a, pos_b), 4))
