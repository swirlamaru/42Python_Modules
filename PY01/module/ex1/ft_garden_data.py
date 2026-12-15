class Plant:
    def __init__(self, name: str, height: str, age: int):
        self.name = name
        self.height = height
        self.age = age

    def show(self):
        print(f"{self.name}: {self.height}, {self.age} days old")


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    rose = Plant("Rose", "25cm", 30)
    sunflower = Plant("Sunflower", "80cm", 45)
    cactus = Plant("Cactus", "15cm", 120)
    rose.show()
    sunflower.show()
    cactus.show()
