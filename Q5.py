""" Q5. Write a Python program using map(), filter(), and reduce() to find the sum of
squares of even numbers. """

from functools import reduce

nums = list(map(int, input("Enter integers separated by spaces: ").split()))

even_nums = list(filter(lambda x: x % 2 == 0, nums))

squares = list(map(lambda x: x ** 2, even_nums))

sum_of_squares = reduce(lambda a, b: a + b, squares, 0)

print("\nEven numbers:", even_nums)
print("Squares of even numbers:", squares)
print("Sum of squares of even numbers:", sum_of_squares)
