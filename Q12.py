""" Write a program that accepts a word from the user and displays all the line numbers
in which that word occurs in a text file. """

# Program to display line numbers where a word occurs in a text file

# Input file name
input_file = "input.txt"

# Accept the word to search
search_word = input("Enter the word to search for: ").lower()

try:
    # Open the file for reading
    with open(input_file, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # Track line numbers where the word occurs
    found_lines = []

    for i, line in enumerate(lines, start=1):
        # Convert line to lowercase for case-insensitive comparison
        if search_word in line.lower():
            found_lines.append(i)

    # Display the result
    if found_lines:
        print(f"\nThe word '{search_word}' occurs in the following line(s): {found_lines}")
    else:
        print(f"\nThe word '{search_word}' was not found in the file.")

except FileNotFoundError:
    print(f"Error: The file '{input_file}' was not found.")
except Exception as e:
    print("An error occurred:", e)
