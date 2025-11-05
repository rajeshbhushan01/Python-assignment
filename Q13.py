""" Given a CSV file containing a single column of integers, write a program to count
how many numbers are odd. """

import csv


input_file = "numbers.csv"

try:
    
    with open(input_file, "r", encoding="utf-8") as file:
        reader = csv.reader(file)
       
        odd_count = 0

      
        for row in reader:
            if row: 
                num = int(row[0])
                if num % 2 != 0:
                    odd_count += 1

    
    print(f"Total number of odd integers in '{input_file}': {odd_count}")

except FileNotFoundError:
    print(f"Error: File '{input_file}' not found.")
except ValueError:
    print("Error: File contains non-integer data.")
except Exception as e:
    print("An unexpected error occurred:", e)
