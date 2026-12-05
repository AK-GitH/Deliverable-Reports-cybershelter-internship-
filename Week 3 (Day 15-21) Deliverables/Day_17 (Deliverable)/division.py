#divides two numbers entered by the user with exception handling
def main():
    try:

        #float() turns the input text into a number, decimals allowed
        a = float(input("Enter the first number: "))
        b = float(input("Enter the second number: "))

        result = a / b
        print(f"{a} / {b} = {result}")

    #C1: float() fails on letters or empty input, so  error is caught (does not crash).
    except ValueError:
        print("Error, please enter numbers only")

    #C2: dividing by zero is not possible, so python raises an error
    except ZeroDivisionError:
        print("Error, cannot divide by zero")

    #always runs at the end, whether an error happened or not
    finally:
        print("Calculation done")


if __name__ == "__main__":
    main()