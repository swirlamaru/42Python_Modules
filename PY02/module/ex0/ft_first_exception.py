def input_temperature(temp_str: str) -> int:
    try:
        temp = int(temp_str)
        print("Temperature successfully converted to int")
        return temp
    except ValueError:
        print("Error when converting the temperature.")


def test_temperature() -> None:
    print("valid input: input_temperature(\"25\")")
    input_temperature("25")
    print("\ninvalid input: input_temperature(\"abc\")")
    input_temperature("abc")
    print("\nFunction is still running")


if __name__ == "__main__":
    print("=== Garden Temperature ===\n")
    test_temperature()
