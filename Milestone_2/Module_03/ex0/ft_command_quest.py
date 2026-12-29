import sys


def ft_command_quest() -> None:
    av = sys.argv
    size = len(av)
    print("=== Command Quest ===")
    print(f"Program name: {av[0]}")
    if size == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {size - 1}")
        for i in range(1, size):
            print(f"Argument {i}: {av[i]}")
    print(f"Total arguments: {size}")
