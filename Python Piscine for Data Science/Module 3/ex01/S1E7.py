from S1E9 import Character


class Baratheon(Character):
    """Class representing a member of House Baratheon."""

    def __init__(self, first_name, is_alive=True):
        """Build a Baratheon with its family physical traits."""
        super().__init__(first_name, is_alive)
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "dark"

    def die(self):
        """Set is_alive to False, the character is now dead."""
        self.is_alive = False

    def __str__(self):
        """Return a readable string with the family's traits."""
        return (f"Vector: ('{self.family_name}', '{self.eyes}', "
                f"'{self.hairs}')")

    def __repr__(self):
        """Return the same string as __str__ for consistency."""
        return self.__str__()


class Lannister(Character):
    """Class representing a member of House Lannister."""

    def __init__(self, first_name, is_alive=True):
        """Build a Lannister with its family physical traits."""
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"

    def die(self):
        """Set is_alive to False, the character is now dead."""
        self.is_alive = False

    def __str__(self):
        """Return a readable string with the family's traits."""
        return (f"Vector: ('{self.family_name}', '{self.eyes}', "
                f"'{self.hairs}')")

    def __repr__(self):
        """Return the same string as __str__ for consistency."""
        return self.__str__()

    @classmethod
    def create_lannister(cls, first_name, is_alive=True):
        """Create a new Lannister in a chain, straight from the class."""
        return cls(first_name, is_alive)


def main():
    """Run a few tests on the Baratheon and Lannister classes."""
    robert = Baratheon("Robert")
    print(robert.__dict__)
    print(robert.__str__)
    print(robert.__repr__)
    print(robert.is_alive)
    robert.die()
    print(robert.is_alive)
    print(robert.__doc__)
    print("---")
    cersei = Lannister("Cersei")
    print(cersei.__dict__)
    print(cersei.__str__)
    print(cersei.is_alive)
    print("---")
    jaine = Lannister.create_lannister("Jaine", True)
    print(f"Name : {jaine.first_name, type(jaine).__name__}, "
          f"Alive : {jaine.is_alive}")


if __name__ == "__main__":
    main()
