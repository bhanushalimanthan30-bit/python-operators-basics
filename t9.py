# Write a program that uses and & or operators to check multiple conditions.

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
if num1 > 0 and num2 > 0:
    print("Both numbers are positive.")
elif num1 > 0 or num2 > 0:
    print("At least one number is positive.")
else:
    print("Neither number is positive.")