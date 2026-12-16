class calculator:
    """A calculator doing dot product and vector addition/subtraction."""

    @staticmethod
    def dotproduct(v1, v2):
        """Compute and print the dot product of two vectors."""
        result = sum(a * b for a, b in zip(v1, v2))
        print(f"Dot product is: {result}")

    @staticmethod
    def add_vec(v1, v2):
        """Compute and print the element-wise sum of two vectors."""
        result = [float(a + b) for a, b in zip(v1, v2)]
        print(f"Add Vector is : {result}")

    @staticmethod
    def sous_vec(v1, v2):
        """Compute and print the element-wise difference of two vectors."""
        result = [float(a - b) for a, b in zip(v1, v2)]
        print(f"Sous Vector is: {result}")


def main():
    """Run a few tests on the calculator static methods."""
    a = [5, 10, 2]
    b = [2, 4, 3]
    calculator.dotproduct(a, b)
    calculator.add_vec(a, b)
    calculator.sous_vec(a, b)


if __name__ == "__main__":
    main()
