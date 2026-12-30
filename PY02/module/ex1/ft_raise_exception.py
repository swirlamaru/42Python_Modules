def input_temperature(temp_str: str) -> int:
    temp = -1
    try:
        temp = int(temp_str)
    except ValueError:
        print("Error when converting the temperature.")
        return
    try:
        if (temp < 0 or temp > 40):
            raise ValueError("degree selected is extreme")
    except ValueError:
        print("The temperature should be between ", end="")
        print("0 and 40 degrees Celius (0 and 40 are included)")
        return
    print(f"Temperature successfully entered ({temp})")
    if (temp == -1):
        print("Error when converting the temperature.")
        return
    return temp


def test_temperature() -> None:
    print("valid input: input_temperature(\"25\")")
    input_temperature("25")
    print("\ninvalid input: input_temperature(\"abc\")")
    input_temperature("abc")
    print("\ninvalid input: extreme temperature -> input_temperature(\"-10\")")
    input_temperature("-10")
    print("invalid input: extreme temperature -> input_temperature(\"80\")")
    input_temperature("80")
    print("\nFunction is still running")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===\n")
    test_temperature()
