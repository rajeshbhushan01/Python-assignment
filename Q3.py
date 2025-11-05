 # Write Python program that uses a recursive function to compute the factorial of a given non-negative integer.
# Recursive function to calculate factorial
def factorial(n):
    if n == 0 or n == 1:    
        return 1
    else:
        return n * factorial(n - 1)   


num = int(input("Enter a non-negative integer: "))

if num < 0:
    print("Factorial is not defined for negative numbers.")
else:
    result = factorial(num)
    print(f"Factorial of {num} is {result}")
