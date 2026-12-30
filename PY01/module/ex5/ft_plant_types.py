class Plant:
    def __init__(self, n: str, h: float, a: int):
        self._day_of_week = -1
        self._name = n
        self._height = h
        self._plant_age = a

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

    def age(self, value: int) -> None:
        self.set_age(value)

    def show(self):
        n = self.get_name()
        h = self.get_height()
        a = self.get_age()
        print(f"{n}: {h}cm, {a} days old")

    def grow(self):
        grow_index = 0.8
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


class Flower(Plant):
    def __init__(self, n: str, h: float, a: int, c: str):
        super().__init__(n, h, a)
        self._color = c

    def bloom(self) -> None:
        print("Flower just bloomed !")

    def set_color(self, value: str) -> None:
        self._color = value
        print(f"Color updated: {value}")

    def get_color(self) -> str:
        return self._color

    def show(self) -> None:
        n = super().get_name()
        h = super().get_height()
        a = super().get_age()
        print(f"{n}: {h}cm, {a} days old")
        print(f"Flower color: {self.get_color()}")


class Tree(Plant):
    def __init__(self, n: str, h: float, a: int, t: float):
        super().__init__(n, h, a)
        self._trunk_diameter = t

    def produce_shade(self) -> None:
        print("Tree produced more shade !")

    def set_trunk_diameter(self, value: float) -> None:
        self._trunk_diameter = value
        print(f"Trunk diameter updated: {value}")

    def get_trunk_diameter(self) -> float:
        return self._trunk_diameter

    def show(self) -> None:
        n = super().get_name()
        h = super().get_height()
        a = super().get_age()
        print(f"{n}: {h}cm, {a} days old")
        print(f"Trunk diameter: {self.get_trunk_diameter()}")


class Vegetable(Plant):
    def __init__(self, n: str, h: float, a: int, hs: str):
        super().__init__(n, h, a)
        self._harvest_season = hs
        self._nutritional_value = 0

    def set_harvest_season(self, value: str) -> None:
        self._harvest_season = value
        print(f"harvest season updated: {value}")

    def get_harvest_season(self) -> str:
        return self._harvest_season

    def set_nutritional_value(self, value: int) -> None:
        self._nutritional_value = value
        print(f"nutritional value updated: {value}")

    def get_nutritional_value(self) -> int:
        return self._nutritional_value

    def age(self, value: int) -> None:
        self.set_age(value)
        self.set_nutritional_value(value)

    def show(self) -> None:
        n = super().get_name()
        h = super().get_height()
        a = super().get_age()
        print(f"{n}: {h}cm, {a} days old")
        print(f"Harvest season: {self.get_harvest_season()}", end="")
        print(f"Nutritional value: {self.get_nutritional_value()}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    flower = Flower("Rose", 25.0, 30, "Blue")
    tree = Tree("Oak", 200.0, 365, 5.0)
    vegetable = Vegetable("Cactus", 5.0, 90, "September")
    print("=== Flower")
    flower.show()
    print("\n=== Tree")
    tree.show()
    print("\n=== Vegetable")
    print("[asking the cactus to grow and age for 20 days]")
    vegetable.show()
    vegetable.grow()
    vegetable.age(20)
    vegetable.show()
