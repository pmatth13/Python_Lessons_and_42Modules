def input_temperature(temp_str: str) -> int:
    number = int(temp_str)
    if number < 0:
        raise ValueError(f"{number}°C is too cold for plants (min 0°C)")
    if number > 40:
        raise ValueError(f"{number}°C is too hot for plants (max 40°C)")
    return number


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===")
    print()
    print("Input data is '25'")
    try:
        nb = input_temperature("25")
        print(f"Temperature is now {nb}°C")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")

    print()

    print("Input data is 'abc'")
    try:
        nb = input_temperature("abc")
        print(f"Temperature is now {nb}°C")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")

    print()
    print("Input data is '100'")
    try:
        nb = input_temperature("100")
        print(f"Temperature is now {nb}°C")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")

    print()
    print("Input data is '-50'")
    try:
        nb = input_temperature("-50")
        print(f"Temperature is now {nb}°C")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")

    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
