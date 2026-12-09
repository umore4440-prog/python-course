# Lecture 09: Functions
# Topic: Reusable code blocks with parameters and return values

def calculate_area(length, width):
    return length * width

def greet_user(name="Learner"):
    print(f"Welcome to Python, {name}!")

greet_user("Uttam")
area = calculate_area(10, 5)
print("Area of rectangle:", area)
