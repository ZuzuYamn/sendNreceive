import os


def get_bar_width() -> int:
    """Return the width of the progress bar, adapted to the terminal."""
    try:
        columns = os.get_terminal_size().columns
    except OSError:
        columns = 80
    return max(columns - 30, 10)


def display_progress(current: int, total: int, width: int) -> None:
    """Redraw the progress bar on the current terminal line."""
    percent = current * 100 // total
    filled = width * current // total
    bar = ("=" * filled).ljust(width)
    print(f"\r{percent:3d}%|[{bar}]| {current}/{total}",
          end="", flush=True)


def ft_tqdm(lst: range) -> None:
    """Yield the items of lst while displaying a progress bar, like tqdm."""
    total = len(lst)
    width = get_bar_width()
    for index, item in enumerate(lst, start=1):
        yield item
        display_progress(index, total, width)
    print()


def main():
    """Demonstrate the progress bar on a range of 333 items."""
    for _ in ft_tqdm(range(333)):
        pass


if __name__ == "__main__":
    main()
