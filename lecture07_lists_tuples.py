# Lecture 07: Lists and Tuples
# Topic: Managing a shopping list (mutable) and fixed coordinates (immutable)

fruits = ["apple", "banana", "mango"]
fruits.append("orange")
fruits.remove("banana")
fruits.sort()

print("Updated Fruit List:", fruits)
print("Total Fruits:", len(fruits))

# Tuple (cannot be changed after creation)
dimensions = (1920, 1080)
print("Screen Resolution:", dimensions[0], "x", dimensions[1])
