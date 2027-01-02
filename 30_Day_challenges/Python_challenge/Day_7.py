# day 7. write a function called `is_even` that takes a number and returns True or False
# then call it on 3 different numbers. you already figured out the hard part on day 5.

def is_even(num):       # Build the function call
    if num % 2 == 0:    # Check if the reduced by 2 can divide evenly
        return True     # Return True if even and False if odd
    else:
        return False

# Create 3 varible with calls to the next number
num1 = int(input(f'What is your number?: '))
num2 = int(input(f'What is your next number?: '))
num3 = int(input(f'What is last number?: '))

#print the frunction call with each num varible from above
print(is_even(num1))
print(is_even(num2))
print(is_even(num3))