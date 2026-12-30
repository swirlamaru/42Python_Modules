class Plant:

    def __init__(self, name: str, height: float, age: int):
        self.day_of_week = None
        self.name = name
        self.height = height
        self.plant_age = age

    def show(self):
        print(f"{self.name}: {self.height}cm, {self.plant_age} days old")

    def grow(self):
        grow_index = 0.8
        if (self.name == "Rose"):
            grow_index = 1.2
        elif (self.name == "Tulip"):
            grow_index = 0.4
        if (self.day_of_week is None):
            self.day_of_week = 0
        if (self.day_of_week != 6):
            print(f"=== Day {self.height + 1} ===")
            self.show()
            self.height = round(self.height + grow_index, 1)
            self.plant_age += 1
            self.day_of_week += 1
            self.grow()
        elif (self.day_of_week == 6):
            self.day_of_week = None
            print(f"Growth this week: {self.height}cm")
            return

    def age(self):
        return self.plant_age


if __name__ == "__main__":
    print("=== Garden Factory Output ===")
    plant0 = Plant("Rose", 25.0, 30)
    plant1 = Plant("Oak", 200.0, 365)
    plant2 = Plant("Cactus", 5.0, 90)
    plant3 = Plant("Sunflower", 85.5, 45)
    plant4 = Plant("Fern", 15.0, 120)
    for plant in [plant0, plant1, plant2, plant3, plant4]:
        print("Created: ", end="")
        plant.show()
