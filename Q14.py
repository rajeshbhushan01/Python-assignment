""" Q14. Create a Python program to rename, copy, and delete a file using the os module.
Ensure exception handling for file access errors. """

import os
import shutil

# File names
source_file = "example.txt"       # Original file name
renamed_file = "renamed_example.txt"  # New name
copied_file = "copy_example.txt"      # Copy destination

try:
    #  Rename the file
    if os.path.exists(source_file):
        os.rename(source_file, renamed_file)
        print(f"File renamed to '{renamed_file}'.")
    else:
        raise FileNotFoundError(f"'{source_file}' does not exist.")

    #  Copy the file
    shutil.copy(renamed_file, copied_file)
    print(f"File copied as '{copied_file}'.")

    # Delete the copied file
    if os.path.exists(copied_file):
        os.remove(copied_file)
        print(f"Copied file '{copied_file}' deleted successfully.")

except FileNotFoundError as e:
    print("Error:", e)
except PermissionError:
    print("Error: Permission denied while accessing the file.")
except Exception as e:
    print("An unexpected error occurred:", e)
else:
    print("\nAll file operations completed successfully!")
finally:
    print("Program execution finished.")
