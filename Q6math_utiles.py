""" Create a user-defined module named math_utils with functions for prime checking,
factorial, and Fibonacci generation. Import and use it in another program. """

"""  Step 1: Create a Module File → Q6math_utils.py
Save this file in the same folder as your main program. """
# Q6math_utils.py
# A user-defined math utility module

# Function 1: Prime checking
def is_prime(n):
    """Check if a number is prime."""
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


# Function 2: Factorial (using recursion)
def factorial(n):
    """Compute factorial of a non-negative integer."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# Function 3: Fibonacci sequence generator
def fibonacci(n):
    """Generate a list of the first n Fibonacci numbers."""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]

    fib_list = [0, 1]
    for i in range(2, n):
        fib_list.append(fib_list[-1] + fib_list[-2])
    return fib_list

""" Step 2: Create Another Program → main_program.py

This script imports and uses the module functions. """
# main_program.py
import Q6math_utiles   # Import the user-defined module

# Prime check
num = int(input("Enter a number to check if it’s prime: "))
if Q6math_utiles.is_prime(num):
    print(f"{num} is a prime number.")
else:
    print(f"{num} is not a prime number.")

# Factorial
n = int(input("\nEnter a number to find its factorial: "))
print(f"Factorial of {n} = {Q6math_utiles.factorial(n)}")

# Fibonacci
terms = int(input("\nEnter number of Fibonacci terms: "))
fib_series = Q6math_utiles.fibonacci(terms)
print(f"First {terms} Fibonacci numbers: {fib_series}")
