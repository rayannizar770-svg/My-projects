class Plant:
    name: str
    age: int
    length: int

    def show(self) -> None:
        print(self.name, ":  ", self.length, "cm, ", self.age,
              " days old", sep="")


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    rose = Plant()
    rose.name = "Rose"
    rose.length = 25
    rose.age = 30
    rose.show()
    sunflower = Plant()
    sunflower.name = "Sunflower"
    sunflower.age = 45
    sunflower.length = 80
    sunflower.show()
    cactus = Plant()
    cactus.name = "Cactus"
    cactus.age = 120
    cactus.length = 15
    cactus.show()
