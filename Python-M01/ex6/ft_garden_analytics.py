class Plant:
    class _Stats:
        def __init__(self) -> None:
            self._grow = 0
            self._age = 0
            self._show = 0

        def add_grow(self) -> None:
            self._grow += 1

        def add_age(self) -> None:
            self._age += 1

        def add_show(self) -> None:
            self._show += 1

        def display(self) -> None:
            print(f"Stats: {self._grow} grow, {self._age} age, {self._show}"
                  " show")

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
        self._stats = Plant._Stats()

    @staticmethod
    def is_more_than_year(days: int) -> bool:
        return days > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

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
        self._stats.add_grow()
        for _ in range(i):
            self._height += self.growth_rate

    def age(self, i: int) -> None:
        self._stats.add_age()
        for _ in range(i):
            self._days += 1

    def show(self) -> None:
        self._stats.add_show()
        print(f"{self.name}: {self._height:.1f}cm, {self._days}"
              " days old")

    def display_stats(self) -> None:
        self._stats.display()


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
        print(f" Color: {self.color}")
        if self.blooming:
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str,
                 growth_rate: float = 1.0) -> None:
        super().__init__(name, height, age, color, growth_rate)
        self.nbr_seed = 0

    def bloom(self) -> None:
        super().bloom()
        self.nbr_seed = 42

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.nbr_seed}")


class Tree(Plant):
    class _TreeStats(Plant._Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade = 0

        def add_shade(self) -> None:
            self._shade += 1

        def display(self) -> None:
            super().display()
            print(f" {self._shade} shade")

    def __init__(self, name: str, height: float, age: int, trunk_diameter:
                 float, growth_rate: float = 1.0) -> None:
        super().__init__(name, height, age, growth_rate)
        self.trunk_diameter = trunk_diameter
        self._tree_stats = Tree._TreeStats()
        self._stats = self._tree_stats

    def produce_shade(self) -> None:
        self._tree_stats.add_shade()
        print(f"Tree {self.name} now produces a shade of "
              f"{self.get_height():.1f}cm long and "
              f"{self.trunk_diameter:.1f}cm wide.")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")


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
        print(f" Harvest season: {self.harvest_season}\n"
              f" Nutritional value: {round(self.nutritional_value)}")


def display_plant_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.display_stats()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_more_than_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_more_than_year(400)}")
    print()

    print("=== Flower")
    p1 = Flower("Rose", 15.0, 10, "red")
    p1.show()
    display_plant_stats(p1)
    print("[asking the rose to grow and bloom]")
    p1.grow(8)
    p1.bloom()
    p1.show()
    display_plant_stats(p1)
    print()

    print("=== Tree")
    p2 = Tree("Oak", 200.0, 365, 5.0)
    p2.show()
    display_plant_stats(p2)
    print("[asking the oak to produce shade]")
    p2.produce_shade()
    display_plant_stats(p2)
    print()

    print("=== Seed")
    p4 = Seed("Sunflower", 80.0, 45, "yellow")
    p4.show()
    print("[make sunflower grow, age and bloom]")
    p4.grow(30)
    p4.age(20)
    p4.bloom()
    p4.show()
    display_plant_stats(p4)
    print()

    print("=== Anonymous")
    a = Plant.anonymous()
    a.show()
    display_plant_stats(a)
