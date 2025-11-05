""" Write a program that reads a text file and replaces all occurrences of a given word
with another word. Save the modified content into a new file."""


input_file = "input.txt"
output_file = "output.txt"

old_word = input("Enter the word to be replaced: ")
new_word = input("Enter the new word: ")

try:
    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()

   
    modified_text = text.replace(old_word, new_word)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(modified_text)

    print(f"\nAll occurrences of '{old_word}' have been replaced with '{new_word}'.")
    print(f"Modified content has been saved to '{output_file}' successfully!")

except FileNotFoundError:
    print(f"Error: The file '{input_file}' was not found.")
except Exception as e:
    print("An error occurred:", e)
