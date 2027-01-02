# Stacks and Queues are not about storing data but controlling the order you get that data back

# --------------------------------------------STACKS-----------------------------------------------------

# Follows the LIFO rule of first in last out. Think of it like a stack of plates the last one set on the stack gets cleaned first
# A stack allows 2 main operations, push and pop, that happen on both end the top of the stack
# Push sets and item on the top of the stack and pop removes the top item of the stack
# Stack are O(1) due to only needing the top of the stack

# Stack build in python:
# Start by building out the function
def is_balanced(text):
    stack = []                                  # Create a empty list to appened to
    pairs = {')': '(', ']' : '[', '}' : '{'}    # Build a dict with key val pairs for the closed brackets to match open Brackets
    for ch in text:                             # Loop through the text parameter for the closing and open brackets
        if ch in '([{':                         # iterate the 'ch' with a open bracket
            stack.append(ch)                    # Append the ch to the stack if the order is right
        elif ch in ')]}':                       # iterate the 'ch' with a open bracket
            if not stack:                       # If the ch is not one of teh options return False
                return False
            if stack.pop() != pairs(ch):        # Checks if the stack top item does not match the pair value
                return False

# ------------------------------------------------QUEUES------------------------------------------------------------

# FIFO First In First Out
# Operates by bring the 1st element in via enqueue to the back of the list then removing one by dequeue from teh front of the list
# When using a dequeue on and array is runs at O(n) but O(1) with a Linked list