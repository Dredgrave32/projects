# day 5. ask for a number and print if its even or odd. `%` is what you want, look it up if you forgot how it works.

#Step 1: Create a Function to fin if a num is odd or not
def odd(num):
    if num % 2 == 0:
        return (f'You Number is even')
    else:
        return (f'You Number is odd')

# Step 2: Build the varible to take an integer input
num = int(input('What is you Number?: '))
# Step 3: Print out the function call with the num variable inside to return the odd or even statement
print(odd(num))