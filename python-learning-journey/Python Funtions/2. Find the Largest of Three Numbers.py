def find_largest(a, b, c):
  return max(a, b, c)


# User input
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))
print("Largest number:", find_largest(num1, num2, num3))
