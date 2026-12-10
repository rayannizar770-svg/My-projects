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

    def age(self) -> None:
        self._age = self._age + 1

    def grow(self) -> None:
        self.length = self._length + 2.5
        self.length = round(self._length, 1)


class Flower(Plant):

    def __init__(self, age: int, name: str, length: float, color: str) -> None:
        super().__init__(age, name, length)
        self._color = color
        self._bloomed = False

    def bloom(self) -> None:
        self._bloomed = True

    def show(self) -> None:
        super().show()
        print("Color:", self._color)
        if self._bloomed == 0:
            print(self._name, "has not bloomed yet")
        else:
            print(self._name, "is blooming beautifully!")


class Tree(Plant):
    def __init__(self, age: int, name: str,
                 length: float, trunk_dia: float) -> None:
        super().__init__(age, name, length)
        self._trunk_dia = trunk_dia

    def show(self) -> None:
        super().show()
        print("Trunk diameter: ", self._trunk_dia, "cm", sep="")

    def produce_shade(self) -> None:
        print("Tree ", self._name,
              " now produces a shade of ", self.get_height(),
              "cm long and ", self._trunk_dia, "cm wide.", sep="")
class Vegetable(Plant):
    def __init__(self, age: int, name: str, length: float, harvest_s: str) -> None:
        super().__init__(age, name, length)
        self.harvest_s = harvest_s
        self._value = 0
