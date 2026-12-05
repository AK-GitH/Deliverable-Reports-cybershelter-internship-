#returns true if n is a prime number or else false
def is_prime(n: int) -> bool:

    #C1: 0, 1 and negative numbers are not prime
    if n < 2:
        return False 

    #non-prime n always has a factor at or below its square root, so check divisors up to sq root(n) is enough
    for divisor in range(2, int(n ** 0.5) + 1):
        
        #divides evenly, so n has a factor other than 1 and itself
        if n % divisor == 0:
            return False

    #no divisor found, thus n is prime
    return True


def main() -> None:
    
    #remove leading and trailing spaces from the input
    text = input("Enter a whole number: ").strip()

    #C2: int() fails on letters, decimals and empty input, so error is caught and reported instead of crashing
    try:
        number = int(text)
    except ValueError:
        print(f"Error: '{text}' is not a whole number")
        return

    if is_prime(number):
        print(f"{number} is prime")
    else:
        print(f"{number} is not prime")


if __name__ == "__main__":
    main()