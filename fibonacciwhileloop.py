# Fibonacci Series using while loop

n = int(input("Enter how many Fibonacci numbers to display: "))

a, b = 0, 1
count = 0

print("Fibonacci series using while loop:")

while count < n:
    print(a, end=" ")
    a, b = b, a + b
    count += 1
