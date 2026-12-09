# Lecture 10: File Handling
# Topic: Creating, writing, and reading a text file

filename = "notes.txt"

with open(filename, "w") as f:
    f.write("Python File Handling Practice\n")
    f.write("Line 2: Learning Git and GitHub.\n")

print("--- Reading File Content ---")
with open(filename, "r") as f:
    content = f.read()
    print(content)
