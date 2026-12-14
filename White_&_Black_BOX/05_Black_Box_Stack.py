# ASSIGNMENT - 6: Equivalence Class Partitioning
# Black Box Testing
# Question 5: Write a Python program to perform PUSH, POP and PEEK
# operations on a stack of capacity 3 and test overflow and underflow.

stack = []

# PUSH
if len(stack) < 3:
    stack.append(10)
    print("Item added :", stack)
else:
    print("Stack Overflow")

# POP
if len(stack) > 0:
    item = stack.pop()
    print("Removed :", item)
else:
    print("Stack Underflow")

# PEEK
if len(stack) > 0:
    print("Top item :", stack[-1])
else:
    print("Stack is Empty")

# OUTPUT (when the original program is run as written):
# Item added : [10]
# Removed : 10
# Stack is Empty
#
# Equivalence class test cases:
# Valid: Push 10 into an empty stack [].
# Item added : [10]
# Invalid 1: Push into a full stack [10, 20, 30].
# Stack Overflow
# To test, change the initial stack to [10, 20, 30].
# Invalid 2: Pop from an empty stack [].
# Stack Underflow
# To test, keep stack = [] and skip the PUSH block before running POP.
