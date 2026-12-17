from typing import Any


def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """Compute mean, median, quartile, std or var of args, as asked in kwargs."""
    for value in kwargs.values():
        try:
            if value == "mean":
                print(f"mean : {sum(args) / len(args)}")
            elif value == "median":
                sorted_args = sorted(args)
                n = len(sorted_args)
                mid = n // 2
                if n % 2 == 0:
                    median = (sorted_args[mid - 1] + sorted_args[mid]) / 2
                else:
                    median = sorted_args[mid]
                print(f"median : {median}")
            elif value == "quartile":
                sorted_args = sorted(args)
                n = len(sorted_args)
                q1 = float(sorted_args[n // 4])
                q3 = float(sorted_args[(3 * n) // 4])
                print(f"quartile : [{q1}, {q3}]")
            elif value == "std" or value == "var":
                mean = sum(args) / len(args)
                variance = sum((x - mean) ** 2 for x in args) / len(args)
                if value == "var":
                    print(f"var : {variance}")
                else:
                    print(f"std : {variance ** 0.5}")
        except (ZeroDivisionError, IndexError):
            print("ERROR")


def main():
    """Run the tester example from the subject."""
    ft_statistics(1, 42, 360, 11, 64, toto="mean", tutu="median", tata="quartile")
    print("-----")
    ft_statistics(5, 75, 450, 18, 597, 27474, 48575, hello="std", world="var")
    print("-----")
    ft_statistics(5, 75, 450, 18, 597, 27474, 48575,
                  ejfhhe="heheh", ejdjdejn="kdekem")
    print("-----")
    ft_statistics(toto="mean", tutu="median", tata="quartile")


if __name__ == "__main__":
    main()
