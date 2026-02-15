num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

print("Before swapping:", num1, num2, num3)

# Swapping the three numbers
num1, num2, num3 = num2, num3, num1

print("After swapping:", num1, num2, num3)