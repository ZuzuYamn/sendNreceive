from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """Class representing Joffrey, a King mixing two houses."""

    def __init__(self, first_name, is_alive=True):
        """Build the King using the Baratheon lineage by default."""
        Baratheon.__init__(self, first_name, is_alive)

    def get_eyes(self):
        """Return the current eyes color."""
        return self._eyes

    def set_eyes(self, value):
        """Change the eyes color."""
        self._eyes = value

    def get_hairs(self):
        """Return the current hairs color."""
        return self._hairs

    def set_hairs(self, value):
        """Change the hairs color."""
        self._hairs = value

    eyes = property(get_eyes, set_eyes)
    hairs = property(get_hairs, set_hairs)


def main():
    """Run a few tests on the King class."""
    joffrey = King("Joffrey")
    print(joffrey.__dict__)
    joffrey.set_eyes("blue")
    joffrey.set_hairs("light")
    print(joffrey.get_eyes())
    print(joffrey.get_hairs())
    print(joffrey.__dict__)


if __name__ == "__main__":
    main()
