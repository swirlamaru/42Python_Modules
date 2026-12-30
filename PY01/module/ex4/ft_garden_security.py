class Plant:
    def __init__(self, n: str, h: float, a: int):
        self._day_of_week = -1
        self._name = n
        self._height = h
        self._plant_age = a

    # Properties (getters, setters)
    def set_name(self, value: str):
        self._name = value

    def set_height(self, value: float):
        if (value >= 0):
            self._height = value
            print(f"Height updated: {value}cm")
        else:
            print("Didn't changed plant height, it can't be negative.")
            print("Height updated rejected")

    def set_age(self, value: int):
        if (value >= 0):
            self._plant_age = value
            print(f"Age updated: {value} days old")
        else:
            print("Didn't changed plant age it can't be negative.")
            print("Age updated rejected")

    def set_dayofweek(self, value: int):
        try:
            self._day_of_week = value
            print(f"Day of week updated: {value}")
        except ValueError:
            print("Error day_of_week can't be None")

    def get_name(self) -> str:
        return self._name

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._plant_age

    def get_dayofweek(self) -> int:
        return self._day_of_week

    def show(self):
        n = self.get_name()
        h = self.get_height()
        a = self.get_age()
        print(f"{n}: {h}cm, {a} days old")

    def grow(self):
        grow_index = 0.8
        if (self.get_name() == "Rose"):
            grow_index = 1.2
        elif (self.get_name() == "Tulip"):
            grow_index = 0.4
        if (self._day_of_week == -1):
            self.set_dayofweek(0)
        if (self.get_dayofweek() != 6):
            print(f"=== Day {self._height + 1} ===")
            self.show()
            self.set_height(round(self.get_height() + grow_index, 1))
            self.set_age(self.get_age() + 1)
            self.set_dayofweek(self.get_dayofweek() + 1)
            self.grow()
        elif (self.get_dayofweek() == 6):
            self.set_dayofweek(-1)
            print(f"Growth this week: {self.get_height()}cm")
            return


if __name__ == "__main__":
    print("=== Garden Security System ===")
    plant = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    plant.show()
    print()
    plant.set_height(25)
    plant.set_age(30)
    print("\n")
    plant.set_height(-10)
    plant.set_age(-10)
    print("Current state: ", end="")
    plant.show()
