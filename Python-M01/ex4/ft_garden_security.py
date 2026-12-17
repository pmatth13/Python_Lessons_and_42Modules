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

    def grow(self) -> None:
        self._height += self.growth_rate

    def age(self) -> None:
        self._days += 1

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._days}"
              " days old")


if __name__ == "__main__":
    p1 = Plant("Rose", 15.0, 10, 0.8)
    print("=== Garden Security System ===")
    print("Plant created:", end=" ")
    p1.show()
    print()

    p1.set_height(25)
    p1.set_age(30)
    print()

    if not p1.set_height(-10):
        print("Height update rejected")
    if not p1.set_age(-10):
        print("Age update rejected")

    print()
    print("Current state:", end=" ")
    p1.show()
