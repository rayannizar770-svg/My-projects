class Plant:
    name: str
    p_age: int
    length: float

    def show(self) -> None:
        print(self.name, ":  ", self.length, "cm, ", self.p_age,
              " days old", sep="")

    def __init__(self, p_age: int, name: str, length: float) -> None:
        self.name = name
        self.p_age = p_age
        self.length = length


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    rose = Plant(30, "Rose", 25.0)
    print("Created: ", end="")
    rose.show()
    oak = Plant(365, "Oak", 200.0)
    print("Created: ", end="")
    oak.show()
    cactus = Plant(90, "Cactus", 5.0)
    print("Created: ", end="")
    cactus.show()
    sunflower = Plant(45, "Sunflower", 80.0)
    print("Created: ", end="")
    sunflower.show()
    fern = Plant(120, "Fern", 15.0)
    print("Created: ", end="")
    fern.show()
