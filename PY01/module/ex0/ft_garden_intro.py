class Plant:
    def __init__(self, n: str, h: str, a: int):
        self.name = n
        self.height = h
        self.age = a


if __name__ == "__main__":
    plant = Plant("Rose", "25cm", 30)
    print("=== Welcome to My Garden ===")
    print(f"""Plant: {plant.name}
    Height: {plant.height}
    Age: {plant.age} days""")
