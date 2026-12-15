import time
from datetime import datetime


def format_seconds(seconds: float) -> str:
    return (f"Seconds since January 1, 1970: {seconds:,.4f} "
            f"or {seconds:.2e} in scientific notation")


def format_date(moment: datetime) -> str:
    """Return a date formatted as 'Mon DD YYYY', e.g. 'Oct 21 2022'."""
    return moment.strftime("%b %d %Y")


def main():
    print(format_seconds(time.time()))
    print(format_date(datetime.now()))


if __name__ == "__main__":
    main()
