# ASSIGNMENT - 6: Equivalence Class Partitioning
# Black Box Testing
# Question 4: Write a Python program to check whether a number is a
# palindrome using black box test cases.

num = input("Enter a number : ")
if num.startswith("-") or not num.isdigit():
    print("Invalid Input")
elif num == num[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

# OUTPUT
# Valid (non-negative palindrome number):
# Enter a number : 1331
# Palindrome
# Invalid 1 (negative number):
# Enter a number : -44
# Invalid Input
# Invalid 2 (non-numeric input):
# Enter a number : 12a
# Invalid Input
