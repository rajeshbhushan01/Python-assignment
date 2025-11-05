""" Q15. Write a Python program that takes user input for two numbers and performs division.
Handle exceptions for invalid input, divide by zero, and unexpected errors
gracefully. """


try:
    # Step 1: Take user input
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    # Step 2: Perform division
    result = num1 / num2

except ValueError:
    # Handles non-numeric input (like strings)
    print("Error: Please enter valid numbers only.")

except ZeroDivisionError:
    # Handles divide-by-zero error
    print("Error: Division by zero is not allowed.")

except Exception as e:
    # Handles any other unexpected error
    print("An unexpected error occurred:", e)

else:
    # Executes only if no exception occurred
    print(f"Result: {num1} / {num2} = {result}")

finally:
    # Always runs at the end (cleanup or exit message)
    print("Program execution complete.")
