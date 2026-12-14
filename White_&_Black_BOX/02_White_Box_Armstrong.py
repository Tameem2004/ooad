# ASSIGNMENT - 6: Equivalence Class Partitioning
# White Box Testing
# Question 2: Write a Python program to check whether a number is an
# Armstrong number and demonstrate valid and invalid test cases.

num = input("Enter a number : ")
if num.isdigit():
    power = len(num)
    total = 0
    for digit in num:
        total = total + int(digit) ** power
    if total == int(num):
        print("Armstrong Number")
    else:
        print("Not Armstrong Number")
else:
    print("Invalid Input")

# OUTPUT
# Valid:
# Enter a number : 153
# Armstrong Number
# Invalid 1 (negative number):
# Enter a number : -153
# Invalid Input
# Invalid 2 (letters or symbols):
# Enter a number : hello
# Invalid Input
