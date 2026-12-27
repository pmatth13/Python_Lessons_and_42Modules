def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        5 / 0
    elif operation_number == 2:
        open("/non/existent/file", "r", encoding="utf-8")
    elif operation_number == 3:
        "4" + 5


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    operations = [0, 1, 2, 3, 4]
    for number in operations:
        print(f"Testing operation {number}...")
        try:
            garden_operations(number)
            print("Operation completed successfully")
        except ValueError as e:
            print(f"Caught ValueError: {e}")
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")
        except TypeError as e:
            print(f"Caught TypeError: {e}")

    print()
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
