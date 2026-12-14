# ASSIGNMENT - 6: Equivalence Class Partitioning
# White Box Testing
# Question 1: Write a Python program to check whether a number is a
# palindrome and demonstrate valid and invalid test cases.

num = input("Enter a number : ")
if num.startswith("-") or not num.isdigit():
    print("Invalid Input")
else:
    reverse = num[::-1]
    if num == reverse:
        print("Palindrome")
    else:
        print("Not Palindrome")

# OUTPUT
# Valid:
# Enter a number : 121
# Palindrome
# Invalid 1 (as classified in the assignment):
# Enter a number : 123
# Not Palindrome
# Invalid 2 (non-numeric input):
# Enter a number : abc
# Invalid Input
