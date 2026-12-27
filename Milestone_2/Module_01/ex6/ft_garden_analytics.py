class Plant:
    class Statistics:
        def __init__(self) -> None:
            self._grow_calls: int = 0
            self._age_calls: int = 0
            self._show_calls: int = 0

        def record_grow(self) -> None:
            self._grow_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1

        def display(self) -> None:
            print(f"Stats: {self._grow_calls} grow, {self._age_calls} age, "
                  f"{self._show_calls} show")

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self.height: float = height
        self.age: int = age
        self._stats: "Plant.Statistics" = self._create_statistics()

    def _create_statistics(self) -> "Plant.Statistics":
        return Plant.Statistics()

    @staticmethod
    def is_older_than_a_year(age: int) -> bool:
        return age > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def get_stats(self) -> "Plant.Statistics":
        return self._stats

    def show(self) -> None:
        self._stats.record_show()
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")

    def grow(self) -> None:
        self._stats.record_grow()
        self.height += 8

    def increment_age(self) -> None:
        self._stats.record_age()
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
        self.color: str = color
        self.bloomm: int = 0

    def set_bloom(self) -> None:
        self.bloomm = 1

    def bloom(self) -> None:
        if self.bloomm == 0:
            print(f"{self.name} has not bloomed yet")
        else:
            print(f"{self.name} is blooming beautifully!")

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self.seeds: int = 0

    def produce_seeds(self, count: int) -> None:
        if self.bloomm == 0:
            print(f"{self.name} must bloom before producing seeds")
        else:
            self.seeds = count

    def show(self) -> None:
        super().show()
        self.bloom()
        print(f"Seeds: {self.seeds}")


class Tree(Plant):
    class TreeStatistics(Plant.Statistics):
        def __init__(self) -> None:
            super().__init__()
            self._shade_calls: int = 0

        def record_shade(self) -> None:
            self._shade_calls += 1

        def display(self) -> None:
            super().display()
            print(f"{self._shade_calls} shade")

    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter: float = trunk_diameter

    def _create_statistics(self) -> "Plant.Statistics":
        return Tree.TreeStatistics()

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter:.1f}cm")

    def _tree_stats(self) -> "Tree.TreeStatistics":
        assert isinstance(self._stats, Tree.TreeStatistics)
        return self._stats

    def produce_shade(self) -> None:
        print(f"[asking the {self.name} to produce shade]")
        self._tree_stats().record_shade()
        self.shade()

    def shade(self) -> None:
        print(f"Tree {self.name} now produces a shade of {self.height:.1f}cm"
              f" long and {self.trunk_diameter:.1f}cm wide.")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str) -> None:
        super().__init__(name, height, age)
        self.harvest_season: str = harvest_season
        self.nutrition_value: int = 0

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutrition_value}")

    def grow_older(self, days: int) -> None:
        print(f"[make {self.name} grow and age for {days} days]")
        for _ in range(days):
            self.grow()
            self.increment_age()
        self.nutrition_value = days


def display_plant_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.get_stats().display()


def main() -> None:
    print("=== Garden statistics ===")

    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_a_year(30)}")
    print(f"Is 400 days more than a year? "
          f"-> {Plant.is_older_than_a_year(400)}")

    print("")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    rose.bloom()
    display_plant_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.set_bloom()
    rose.show()
    rose.bloom()
    display_plant_stats(rose)

    print("")

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    display_plant_stats(oak)
    oak.produce_shade()
    display_plant_stats(oak)

    print("")

    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.increment_age()
    sunflower.set_bloom()
    sunflower.produce_seeds(42)
    sunflower.show()
    display_plant_stats(sunflower)

    print("")

    print("=== Anonymous")
    mystery = Plant.anonymous()
    mystery.show()
    display_plant_stats(mystery)


if __name__ == "__main__":
    main()
