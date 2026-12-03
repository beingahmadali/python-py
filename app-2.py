num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1 / num2 if num2 != 0 else "undefined (division by zero)"
print("Simple Arithmetic Operations")
print("\n --Results--")
print("Sum:" , addition)
print("Difference:" , subtraction)
print("Product:" , multiplication)
print("Quotient:" , division)