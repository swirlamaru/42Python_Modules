def garden_operations(operation_number: int) -> None:
    match operation_number:
        case 0:
            try:
                int("abc")
            except ValueError:
                print("[ValueError]: gaved \"abc\" to int()")
        case 1:
            try:
                2 / 0
            except ZeroDivisionError:
                print("[ZeroDivisionError]: tried to divide something by zero")
        case 2:
            try:
                open("what.txt")
            except FileNotFoundError:
                print("[FileNotFoundError]: file not found")
        case 3:
            try:
                "fa" + 2
            except TypeError:
                print("[TypeError]: tried to mix up a string and a int")


def test_error_types() -> None:
    print("Testing operation 0...")
    garden_operations(0)
    print("\nTesting operation 1...")
    garden_operations(1)
    print("\nTesting operation 2...")
    garden_operations(2)
    print("\nTesting operation 3...")
    garden_operations(3)


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===\n")
    test_error_types()
