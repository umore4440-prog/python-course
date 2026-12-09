# Lecture 08: Dictionaries and Sets
# Topic: Storing student details (key-value) and unique subjects

student = {
    "name": "Uttam",
    "course": "Python",
    "marks": 85
}

student["marks"] = 92
student["grade"] = "A"

for key, value in student.items():
    print(f"{key}: {value}")

# Set (automatically removes duplicates)
unique_nums = {1, 2, 2, 3, 4, 4, 5}
print("Unique Numbers:", unique_nums)
