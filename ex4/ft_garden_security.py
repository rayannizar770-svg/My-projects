class Plant:
    _name: str
    _age: int
    _length: float

    def show(self) -> None:
        print(self._name, ":  ", self._length, "cm, ", self._age,
              " days old", sep="")

    def __init__(self, age: int, name: str, length: float) -> None:
        self._name = name
        self._age = 0
        self._length = 0.0
        if length < 0:
            print(self._name, ": Error, height can't be negative", sep="")
        else:
            self._length = length
        if age < 0:
            print(self._name, ": Error, age can't be negative", sep="")
        else:
            self._age = age

    def get_age(self) -> int:
        return self._age

    def get_height(self) -> float:
        return self._length

    def set_height(self, value: float) -> None:
        if value < 0:
            print(self._name, ": Error, height can't be negative", sep="")
            print("Height update rejected")
        else:
            self._length = value
            print("Height updated: ", value, "cm", sep="")

    def set_age(self, value: int) -> None:
        if value < 0:
            print(self._name, ": Error, age can't be negative", sep="")
            print("Age update rejected")
        else:
            self._age = value
            print("Age updated: ", value, " days", sep="")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant(10, "Rose", 15.0)
    print("Plant created: ", end="")
    rose.show()
    rose.set_height(25.0)
    rose.set_age(30)
    rose.set_height(-5.0)
    rose.set_age(-10)
    print("Current state: ", end="")
    rose.show()
