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
        if (self.day_of_week != 7):
            print(f"=== Day {self.day_of_week + 1} ===")
            self.show()
            self.height = round(self.height + grow_index, 1)
            self.plant_age += 1
            self.day_of_week += 1
            self.grow()
        elif (self.day_of_week == 7):
            self.day_of_week = None
            print(f"Growth this week: {self.height}cm")
            return

    def age(self):
        return self.plant_age


if __name__ == "__main__":
    name = input("Plant Name (ex: Rose, Tulip): ")
    height = float(input("Plant Height in centimeters (ex: 1.5): "))
    age = int(input("Plant Age in days: "))
    print("=== Garden Plant Growth ===")
    plant = Plant(name, height, age)
    plant.grow()
