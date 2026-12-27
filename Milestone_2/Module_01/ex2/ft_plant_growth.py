class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self.height: float = height
        self.age: int = age

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")

    def grow(self) -> None:
        self.height += 0.8

    def increment_age(self) -> None:
        self.age += 1

    def get_height(self) -> float:
        return self.height


def main() -> None:
    rose = Plant("Rose", 25.0, 30)
    x = rose.get_height()
    print("=== Garden Plant Growth ===")
    rose.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.increment_age()
        rose.show()
    print(f"Growth this week: {rose.get_height() - x:.1f}cm")


if __name__ == "__main__":
    main()
