# Lecture 04: If-Elif-Else Conditions
# Topic: Checking user age and voting/driving eligibility

name = input("Enter your name: ")
age = int(input("Enter your age: "))

if age < 13:
    print(f"{name}, you are a child.")
elif age < 18:
    print(f"{name}, you are a teenager. Not eligible to vote yet.")
elif age < 60:
    print(f"{name}, you are an adult. Eligible to vote and drive.")
else:
    print(f"{name}, you are a senior citizen.")
