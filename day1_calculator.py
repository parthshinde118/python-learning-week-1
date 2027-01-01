import math

# Taking input from user
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

# Mathematical operations
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

if b != 0:
    print("Division:", a / b)
else:
    print("Division not possible")

print("Power:", a ** b)
print("Square root of first number:", math.sqrt(a))

# Percentage calculation
percentage = (a / b) * 100 if b != 0 else 0
print("Percentage:", percentage)
