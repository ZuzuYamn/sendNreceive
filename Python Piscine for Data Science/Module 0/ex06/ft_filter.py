def ft_filter(function, iterable) -> list:
    """filter(function or None, iterable) --> filter object

Return an iterator yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true."""
    if function is None:
        return [item for item in iterable if item]
    return [item for item in iterable if function(item)]


def main():
    """Show ft_filter on a few examples and print its documentation."""
    print(ft_filter(lambda number: number > 2, [1, 2, 3, 4]))
    print(ft_filter(None, [0, 1, "", "a"]))
    print(ft_filter.__doc__)


if __name__ == "__main__":
    main()
