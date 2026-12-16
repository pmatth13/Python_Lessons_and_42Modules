class Plant():
    def __init__(self, name: str, height: float, age: int,
                 grow: float) -> None:
        self.name = name
        self.height = height
        self.age = age
        self.grow = grow

    def grow_rathe(self) -> None:
        self.height += self.grow

    def old(self) -> None:
        self.age += 1

    def show(self) -> None:
        print("=== Garden Plant Growth ===")
        print(f"{self.name}: {self.height}cm, {self.age} days old")
        start_height = self.height
        for i in range(0, 7):
            self.grow_rathe()
            self.old()
            print(f"=== Day {i + 1} ===")
            print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")
        print(f"Growth this week: {round(self.height - start_height, 1)}cm")


if __name__ == "__main__":
    p1 = Plant("Rose", 25.0, 30, 0.8)
    p1.show()
