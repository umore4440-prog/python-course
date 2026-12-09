# Lecture 11: Error Handling (Try-Except)
# Topic: Preventing crashes from invalid input or division by zero

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    result = num1 / num2
    print("Result:", result)
except ZeroDivisionError:
    print("Error: Cannot divide a number by zero!")
except ValueError:
    print("Error: Please enter valid whole numbers only.")
finally:
    print("Calculation attempt finished.")
