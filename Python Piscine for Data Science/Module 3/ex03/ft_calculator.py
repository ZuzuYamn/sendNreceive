class calculator:
    """A calculator applying operations between a vector and a scalar."""

    def __init__(self, vector):
        """Store the vector (a list of floats) to work on."""
        self.vector = vector

    def __add__(self, scalar):
        """Add the scalar to every element, store and print the result."""
        self.vector = [value + scalar for value in self.vector]
        print(self.vector)

    def __sub__(self, scalar):
        """Subtract the scalar from every element, store and print it."""
        self.vector = [value - scalar for value in self.vector]
        print(self.vector)

    def __mul__(self, scalar):
        """Multiply every element by the scalar, store and print it."""
        self.vector = [value * scalar for value in self.vector]
        print(self.vector)

    def __truediv__(self, scalar):
        """Divide every element by the scalar, store and print it."""
        if scalar == 0:
            print("Error: division by zero")
            return
        self.vector = [value / scalar for value in self.vector]
        print(self.vector)


def main():
    """Run a few tests on the calculator class."""
    v1 = calculator([0.0, 1.0, 2.0, 3.0, 4.0, 5.0])
    v1 + 5
    print("---")
    v2 = calculator([0.0, 1.0, 2.0, 3.0, 4.0, 5.0])
    v2 * 5
    print("---")
    v3 = calculator([10.0, 15.0, 20.0])
    v3 - 5
    v3 / 5


if __name__ == "__main__":
    main()
