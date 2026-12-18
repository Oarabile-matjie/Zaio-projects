import math


def show_menu():
    print("\nCalculator Menu")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Square Root (first number only)")
    print("6. Exponential (a^b)")
    return input("Choose an option (1-6): ").strip()


def read_two_numbers():
    first = float(input("Enter first number: ").strip())
    second = float(input("Enter second number: ").strip())
    return first, second


def main():
    keep_going = True
    while keep_going:
        status = "Operation failed."
        try:
            choice = show_menu()
            if choice not in {"1", "2", "3", "4", "5", "6"}:
                raise ValueError("Please choose 1, 2, 3, 4, 5, or 6.")

            a, b = read_two_numbers()

            if choice == "1":
                result = a + b
            elif choice == "2":
                result = a - b
            elif choice == "3":
                result = a * b
            elif choice == "4":
                if b == 0:
                    raise ZeroDivisionError("Cannot divide by zero.")
                result = a / b
            elif choice == "5":
                if not math.isfinite(a):
                    raise ValueError("Square root needs a normal finite number.")
                if a < 0:
                    raise ValueError("Square root cannot use a negative number.")
                result = math.sqrt(a)
            else:
                if a == 0 and b < 0:
                    raise ZeroDivisionError("0 cannot be raised to a negative power.")
                if a < 0 and not b.is_integer():
                    raise ValueError("This exponential input gives a complex result.")
                result = a ** b

        except ValueError as e:
            print(f"\nInput Error: {e}")
        except ZeroDivisionError as e:
            print(f"\nMath Error: {e}")
        except Exception as e:
            print(f"\nUnexpected Error: {e}")
        else:
            print(f"\nResult: {result}")
            status = "Operation successful."
        finally:
            print(status)
            again = input("Do you want another calculation? (y/n): ").strip().lower()
            keep_going = again in {"y", "yes"}
            if not keep_going:
                print("Goodbye!")


if __name__ == "__main__":
    main()
