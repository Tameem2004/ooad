# ASSIGNMENT - 6: Equivalence Class Partitioning
# White Box Testing
# Question 3: Write a Python program to print the Fibonacci series
# for a given number of terms and demonstrate valid and invalid inputs.

n = input("How many terms ? ")
if n.isdigit() and int(n) > 0:
    n = int(n)
    a = 0
    b = 1
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b
else:
    print("Invalid Input")

# OUTPUT
# Valid:
# How many terms ? 5
# 0 1 1 2 3
# Invalid 1 (zero or negative number of terms):
# How many terms ? 0
# Invalid Input
# How many terms ? -3
# Invalid Input
# Invalid 2 (letters or symbols):
# How many terms ? five
# Invalid Input
