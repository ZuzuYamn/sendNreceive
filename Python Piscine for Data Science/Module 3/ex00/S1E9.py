from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract class representing a Game of Thrones character."""

    def __init__(self, first_name, is_alive=True):
        """Set the first name and the alive state of the character."""
        self.first_name = first_name
        self.is_alive = is_alive

    @abstractmethod
    def die(self):
        """Change the alive state of the character to False."""
        pass


class Stark(Character):
    """Class representing a member of House Stark."""

    def __init__(self, first_name, is_alive=True):
        """Build a Stark character using the parent constructor."""
        super().__init__(first_name, is_alive)

    def die(self):
        """Set is_alive to False, the character is now dead."""
        self.is_alive = False


def main():
    """Run a few tests on the Character and Stark classes."""
    ned = Stark("Ned")
    print(ned.__dict__)
    print(ned.is_alive)
    ned.die()
    print(ned.is_alive)
    print(ned.__doc__)
    print(ned.__init__.__doc__)
    print(ned.die.__doc__)
    print("---")
    lyanna = Stark("Lyanna", False)
    print(lyanna.__dict__)


if __name__ == "__main__":
    main()
