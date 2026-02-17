def factorial(n):
    """This function calculates the factorial of a given number.
    The factorial of a non-negative integer n is the product of all positive integers less than or equal to n."""
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)
number = int(input("Enter a non-negative integer: "))
if number < 0:
    print("Factorial is not defined for negative numbers.")
else:
    result = factorial(number)
    print("The factorial of", number, "is", result)