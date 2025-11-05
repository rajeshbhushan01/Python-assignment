""" Q4. Write Python program that uses a recursive function to find the digital sum of a
given integer."""

def digital_sum(n):
   
    if n < 10:
        return n
    else:
        
        return (n % 10) + digital_sum(n // 10)

num = int(input("Enter a positive integer: "))

if num < 0:
    print("Please enter a non-negative integer.")
else:
    result = digital_sum(num)
    print(f"The digital sum of {num} is {result}")
