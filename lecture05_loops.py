# Lecture 05: Loops (For and While)
# Topic: Multiplication table and countdown

num = int(input("Enter a number for its table: "))
print(f"--- Table of {num} ---")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

print("--- Countdown ---")
count = 5
while count > 0:
    print("Count:", count)
    count -= 1
print("Done!")
