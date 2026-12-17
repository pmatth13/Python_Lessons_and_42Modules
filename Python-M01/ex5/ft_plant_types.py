class Plant:
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float = 1.0) -> None:
        self.name = name
        if height < 0:
            print(f"{name}: Error, height can't be negative")
            height = 0.0
        self._height = height
        if age < 0:
            print(f"{name}: Error, age can't be negative")
            age = 0
        self._days = age
        self.growth_rate = growth_rate

    def get_height(self) -> float:
        return self._height

    def set_height(self, value: float) -> bool:
        if value < 0:
            print(f"{self.name}: Error, height can't be negative")
            return False
        self._height = value
        print(f"Height updated: {value}cm")
        return True

    def get_age(self) -> int:
        return self._days

    def set_age(self, value: int) -> bool:
        if value < 0:
            print(f"{self.name}: Error, age can't be negative")
            return False
        self._days = value
        print(f"Age updated: {value} days")
        return True

    def grow(self, i: int) -> None:
        for _ in range(i):
            self._height += self.growth_rate

    def age(self, i: int) -> None:
        for _ in range(i):
            self._days += 1

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._days}"
              " days old")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str,
                 growth_rate: float = 1.0) -> None:
        super().__init__(name, height, age, growth_rate)
        self.color = color
        self.blooming = False

    def bloom(self) -> None:
        self.blooming = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if self.blooming:
            print(f"{self.name} is blooming beautifully!\n")
        else:
            print(f"{self.name} has not bloomed yet\n")


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int, trunk_diameter:
                 float, growth_rate: float = 1.0) -> None:
        super().__init__(name, height, age, growth_rate)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(f"Tree {self.name} now produces a shade of "
              f"{self.get_height():.1f}cm long and "
              f"{self.trunk_diameter:.1f}cm wide.\n")

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter:.1f}cm")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int, harvest_season: str,
                 growth_rate: float = 1.0) -> None:
        super().__init__(name, height, age, growth_rate)
        self.harvest_season = harvest_season
        self.nutritional_value = 0.0

    def grow(self, i: int) -> None:
        super().grow(i)                    # +2.1 cm par jour
        self.nutritional_value += 0.5 * i  # moitié du +1 par jour

    def age(self, i: int) -> None:
        super().age(i)                     # +1 jour
        self.nutritional_value += 0.5 * i  # autre moitié du +1 par jour

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}\n"
              f"Nutritional value: {round(self.nutritional_value)}\n")


if __name__ == "__main__":
    print("=== Garden Plant Types")

    print("=== Flower")
    p1 = Flower("Rose", 15.0, 10, "red")
    p1.show()
    p1.bloom()
    p1.show()

    print("=== Tree")
    p2 = Tree("Oak", 200, 365, 5)
    p2.show()
    p2.produce_shade()

    print("=== Vegetable")
    p3 = Vegetable("Tomato", 5, 10, "April", 2.1)
    p3.show()
    p3.grow(20)
    p3.age(20)
    p3.show()
