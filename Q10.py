""" Q10. Write a program to read a text file and count the frequency of each word, storing
the result in another file. """

input_file = "input.txt"
output_file = "word_frequency.txt"

try:
  
    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()

    
    
    words = text.lower().replace(",", "").replace(".", "").replace("!", "").replace("?", "").split()

    
    word_count = {}
    for word in words:
        word_count[word] = word_count.get(word, 0) + 1

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("Word Frequency Count\n")
        f.write("--------------------\n")
        for word, count in sorted(word_count.items()):
            f.write(f"{word}: {count}\n")

    print(f"Word frequency has been written to '{output_file}' successfully!")

except FileNotFoundError:
    print(f"Error: The file '{input_file}' was not found.")
except Exception as e:
    print("An error occurred:", e)
