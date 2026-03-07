# times table
number=int(input("Enter a number:"))

print(f"--- Times Table for { number}---")

for i in range (1,13):
    result = number * i
    print(f"{number} x {i} = {result}")