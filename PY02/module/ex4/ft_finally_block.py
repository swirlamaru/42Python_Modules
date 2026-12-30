class GardenError(BaseException):
    def __init__(self):
        self.msg = "Default Garden Error Message"


class PlantError(GardenError):
    def __init__(self, input: str):
        if (input != ""):
            print(input)


class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.day_of_week = None
        self.name = name
        self.height = height
        self.plant_age = age

    def show(self):
        print(f"{self.name}: {self.height}cm, {self.plant_age} days old")

    def water_plant(self, plant_name: str):
        try:
            if (plant_name == "Rotten Potato"):
                raise PlantError("")
            self.name = plant_name.capitalize()
            print(f"Watering {self.name} [OK]")
        except PlantError:
            print(f"Caught PlantError: Can't water this plant: {self.name}")


def test_watering_system():
    onion = Plant("Onion", 23.5, 15)
    tomato = Plant("Tomato", 23.5, 15)
    potato = Plant("Potato", 23.5, 15)
    print("Testing valid plants...")
    print("Opening the watering system...")
    try:
        onion.water_plant("Onion")
        tomato.water_plant("Tomato")
        potato.water_plant("Potato")
    except PlantError:
        print("Caught PlantError: Error during the valid watering test")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing the watering system...")
    print("Opening the watering system...")
    try:
        potato.name = "rotten potato"
        potato.water_plant("Rotten Potato")
        if (potato.name == "ROTTEN POTATO"):
            raise PlantError("")
    except PlantError:
        print("Caught PlantError: Error during the invalid watering test")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing the watering system...")


if __name__ == "__main__":
    print("=== Garden Watering System ===\n")
    test_watering_system()
