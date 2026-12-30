class GardenError(BaseException):
    def __init__(self):
        self.msg = "Default Garden Error Message"


class PlantError(GardenError):
    def __init__(self, input: str):
        if (input != ""):
            print(input)


class WaterError(GardenError):
    def __init__(self, input: str):
        if (input != ""):
            print(input)


if __name__ == "__main__":
    print("=== Custom Garden Error Demo ===")
    try:
        print("\nTesting PlantError")
        raise PlantError("Caught PlantError: The tomato plant is wilting!")
    except PlantError:
        print("-> OK")
    try:
        print("\nTesting WaterError...")
        raise WaterError("Caught WaterError: Not enough water in the tank!")
    except WaterError:
        print("-> OK")
    print("\nTesting catching all garden errors...")
    try:
        raise PlantError("Caught PlantError: The tomato plant is wilting!")
    except GardenError:
        print("-> OK")
    try:
        raise WaterError("Caught WaterError: Not enough water in the tank!")
    except GardenError:
        print("-> OK")
    print("\nAll custom error types work correctly!")
