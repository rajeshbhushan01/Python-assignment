# Fibonacci Series using for loop

n = int(input("Enter how many Fibonacci numbers to display: "))

a, b = 0, 1  

print("Fibonacci series using for loop:")

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b 
