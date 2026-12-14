# ASSIGNMENT - 6: Equivalence Class Partitioning
# Black Box Testing
# Question 6: Write a Python program to access an array element by
# index and demonstrate valid, out-of-range and non-integer indices.

arr = [10, 20, 30, 40, 50]
index = input("Enter index (0 to 4) : ")
if index.lstrip("-").isdigit():
    index = int(index)
    if index >= 0 and index < 5:
        print("Element :", arr[index])
    else:
        print("Index out of range")
else:
    print("Invalid index")

# OUTPUT
# Valid (integer index from 0 to 4):
# Enter index (0 to 4) : 2
# Element : 30
# Invalid 1 (index outside range):
# Enter index (0 to 4) : 5
# Index out of range
# Enter index (0 to 4) : -1
# Index out of range
# Invalid 2 (non-integer index):
# Enter index (0 to 4) : two
# Invalid index
