class Plant:
    def __init__(self, n: str, h: float, a: int):
        self._day_of_week = -1
        self._name = n
        self._height = h
        self._plant_age = a
        self.stat_grow = 0
        self.stat_age = 0
        self.stat_show = 0

    def set_name(self, value: str):
        self._name = value

    def set_height(self, value: float):
        if (value >= 0):
            self._height = value
        else:
            print("Didn't changed plant height, it can't be negative.")

    def set_age(self, value: int):
        if (value >= 0):
            self._plant_age = value
        else:
            print("Didn't changed plant age it can't be negative.")

    def set_dayofweek(self, value: int):
        try:
            self._day_of_week = value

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
        self.stat_show += 1
        n = self.get_name()
        h = self.get_height()
        a = self.get_age()
        print(f"{n}: {h}cm, {a} days old")

    def grow(self):
        self.stat_grow += 1
        grow_index = 0.8
        if (self._day_of_week is -1):
            self.set_dayofweek(0)
        if (self.get_dayofweek() != 6):
            self.set_height(round(self.get_height() + grow_index, 1))
            self.set_age(self.get_age() + 1)
            self.set_dayofweek(self.get_dayofweek() + 1)
            self.grow()
        elif (self.get_dayofweek() == 6):
            self.set_dayofweek(-1)
            print(f"Growth this week: {self.get_height()}cm")
            return

    def age(self):
        self.stat_age += 1
        self.set_age(self.get_age() + 1)

    @staticmethod
    def is_older_than_a_year(age: int) -> bool:
        if (age > 365):
            return True
        else:
            return False

    @classmethod
    def anonymous_ctor(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def show_stats(self) -> None:
        print(f"Stats: {self.stat_grow} grow, {self.stat_age} age, ",
              end="")
        print(f"{self.stat_show} show")


class Flower(Plant):
    def __init__(self, n: str, h: float, a: int, c: str):
        super().__init__(n, h, a)
        self._color = c
        self._bloomed = False

    def bloom(self) -> None:
        if (self.get_bloomed() is False):
            self.set_bloomed(True)
            print("Flower just bloomed !")
        else:
            print("Flower already bloomed")

    def set_color(self, value: str) -> None:
        self._color = value

    def get_color(self) -> str:
        return self._color

    def set_bloomed(self, value: bool) -> None:
        self._bloomed = value

    def get_bloomed(self) -> bool:
        return self._bloomed

    def show(self) -> None:
        n = super().get_name()
        h = super().get_height()
        a = super().get_age()
        print(f"{n}: {h}cm, {a} days old")
        print(f"Flower color: {self.get_color()}")
        if (self.get_bloomed()):
            print("Flower already bloomed.")
        else:
            print("Flower didn't bloomed yet")


class Seed(Flower):
    def __init__(self, n: str, h: float, a: int, c: str):
        super().__init__(n, h, a, c)
        self._seeds = 0

    def set_seeds(self, value: int) -> None:
        self._seeds = value

    def get_seeds(self) -> int:
        return self._seeds

    def bloom(self) -> None:
        super().bloom()
        self.set_seeds(42)
        print(f"seeds: {self.get_seeds()}")

    def show(self) -> None:
        n = super().get_name()
        h = super().get_height()
        a = super().get_age()
        print(f"{n}: {h}cm, {a} days old")
        print(f"Flower color: {self.get_color()}")
        if (self.get_bloomed()):
            print(f"Flower bloomed with {self.get_seeds()}.")
        else:
            print("Flower didn't bloomed yet")


class Tree(Plant):
    def __init__(self, n: str, h: float, a: int, t: float):
        super().__init__(n, h, a)
        self._trunk_diameter = t
        self.shade_nb = 0

    def produce_shade(self) -> None:
        self.shade_nb += 1
        print("Tree produced more shade !")
        print(f"Tree now produces a shade of {self.get_height()}cm long ",
              end="")
        print(f"and {self.get_trunk_diameter()}cm wide.")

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


if __name__ == "__main__":
    print("=== Garden statistics ===")
    flower = Flower("Rose", 25.0, 30, "Blue")
    tree = Tree("Oak", 200.0, 400, 5.0)
    sunflower = Seed("Sunflower", 45.0, 60, "Yellow")
    anon = Plant.anonymous_ctor()
    print("=== Check year-old")
    print("Is 30 days more than a year ? -> ", end="")
    print(flower.is_older_than_a_year(flower.get_age()))
    print("Is 400 days more than a year ? -> ", end="")
    print(tree.is_older_than_a_year(tree.get_age()))
    print("\n=== Flower")
    flower.show()
    flower.show_stats()
    print("[asking the flower to grow and bloom]")
    flower.show()
    flower.grow()
    flower.bloom()
    flower.show_stats()
    print("\n=== Tree")
    tree.show()
    tree.show_stats()
    print("[asking the tree to produce shade]")
    tree.produce_shade()
    tree.show_stats()
    print("\n=== Sunflower")
    sunflower.show()
    sunflower.show_stats()
    print("[asking the sunflower to grow, age and bloom]")
    sunflower.show()
    sunflower.grow()
    sunflower.age()
    sunflower.bloom()
    sunflower.show_stats()
    print("\n=== Anonymous")
    anon.show()
    anon.show_stats()
