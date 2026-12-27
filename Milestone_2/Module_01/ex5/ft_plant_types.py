class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self.height: float = height
        self.age: int = age

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")

    def grow(self) -> None:
        self.height += 2.1

    def increment_age(self) -> None:
        self.age += 1

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self.height = height
            print(f"Height updated: {height}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self.age = age
            print(f"Age updated: {age} days")

    def get_height(self) -> float:
        return self.height

    def get_age(self) -> int:
        return self.age


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.bloomm = 0

    def set_bloom(self) -> None:
        print(f"[asking the {self.name} to bloom]")
        self.bloomm = 1

    def bloom(self) -> None:
        if self.bloomm == 0:
            print(f" {self.name} has not bloomed yet")
        else:
            print(f" {self.name} is blooming beautifully!")

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm,"
              f" {self.age} days old\n Color: {self.color}")


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm,"
              f" {self.age} days old\n"
              f" Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print(f"[asking the {self.name} to produce shade]")

    def shade(self) -> None:
        print(f"Tree {self.name} now produces a shade of {self.height:.1f}cm"
              f" long and {self.trunk_diameter:.1f}cm wide.")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutrition_value = 0

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old\n"
              f" Harvest season: {self.harvest_season}\n"
              f" Nutritional value: {self.nutrition_value}")

    def grow_older(self, days: int) -> None:
        print(f"[make {self.name} grow and age for {days} days]")
        for i in range(days):
            self.grow()
            self.increment_age()
        self.nutrition_value = days


def main() -> None:
    print("=== Garden Security System ===")
    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()
    rose.bloom()
    rose.set_bloom()
    rose.show()
    rose.bloom()

    print("\n=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    oak.show()
    oak.produce_shade()
    oak.shade()

    print("\n=== Vegetable")
    tomato = Vegetable("Tomato", 5, 10, "April")
    tomato.show()
    tomato.grow_older(20)
    tomato.show()


if __name__ == "__main__":
    main()
