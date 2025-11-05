""" Q17. Write a Python program to create two threads - one to print even numbers and another
to print odd numbers up to n. Synchronize the threads to alternate properly. """

import threading

n = int(input("Enter the value of n: "))

condition = threading.Condition()
current = 1  


def print_odd():
    global current
    while current <= n:
        with condition:
           
            if current % 2 == 0:
                condition.wait()
            else:
                print(f"Odd Thread : {current}")
                current += 1
                condition.notify()  


def print_even():
    global current
    while current <= n:
        with condition:
            
            if current % 2 != 0:
                condition.wait()
            else:
                print(f"Even Thread: {current}")
                current += 1
                condition.notify() 



t1 = threading.Thread(target=print_odd)
t2 = threading.Thread(target=print_even)


t1.start()
t2.start()

t1.join()
t2.join()

print("\n✅ Both threads have finished execution.")
