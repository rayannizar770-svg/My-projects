class Plant:
    name: str
    p_age: int
    length: float

    def show(self) -> None:
        print(self.name, ":  ", self.length, "cm, ", self.p_age,
              " days old", sep="")

    def age(self) -> None:
        self.p_age = self.p_age + 1

    def grow(self) -> None:
        self.length = self.length + 2.5
        self.length = round(self.length, 1)


if __name__ == "__main__":
    sunflower = Plant()
    sunflower.name = "Sunflower"
    sunflower.p_age = 45
    sunflower.length = 80.0
    print("=== Garden Plant Growth ===")
    sunflower.show()
    f_l = sunflower.length
    for day in range(1, 8):
        print("=== Day", day, "===")
        sunflower.age()
        sunflower.grow()
        sunflower.show()
    sunflower.length = sunflower.length - f_l
    le = round(sunflower.length, 1)
    print("Growth this week: ", le, "cm")
