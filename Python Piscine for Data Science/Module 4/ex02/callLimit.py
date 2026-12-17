from typing import Any


def callLimit(limit: int):
    """Return a decorator that blocks a function's execution above limit calls."""
    count = 0

    def callLimiter(function):
        """Wrap function so it cannot be called more than limit times."""
        def limit_function(*args: Any, **kwds: Any):
            """Call function if the limit is not reached yet, else warn."""
            nonlocal count
            count += 1
            if count > limit:
                print(f"Error: {function} call too many times")
            else:
                return function(*args, **kwds)
        return limit_function
    return callLimiter


@callLimit(3)
def f():
    """Print f()."""
    print("f()")


@callLimit(1)
def g():
    """Print g()."""
    print("g()")


def main():
    """Run the tester example from the subject."""
    for _ in range(3):
        f()
        g()


if __name__ == "__main__":
    main()
