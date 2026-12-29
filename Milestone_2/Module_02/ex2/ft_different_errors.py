#!/usr/bin/env python3
def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        print(10 / 0)
    elif operation_number == 2:
        open("non/existent/file")
    elif operation_number == 3:
        print("Tomato" + 5)


def test_error_types():
    print("=== Garden Error Types Demo ===")

    for operation in range(5):
        print(f"Testing operation {operation}...")
        try:
            garden_operations(operation)
            print("Operation completed successfully")
        except (ValueError, ZeroDivisionError,
                FileNotFoundError, TypeError) as error:
            print(f"Caught {error.__class__.__name__}: {error}")

    print("\nAll error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
