# Lecture 12: Object-Oriented Programming (OOP) Basics
# Topic: Creating a Class, Constructor (__init__), and Methods

class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no

    def introduce(self):
        print(f"Hi, I am {self.name} and my roll number is {self.roll_no}.")

s1 = Student("Uttam", 101)
s2 = Student("Aditya", 102)

s1.introduce()
s2.introduce()
