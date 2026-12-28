'''# 1. A Loop that prints every item in a list of size 'n'. What is the time Complexity?

a = (1, 2, 3) # Creates a varible list at O(1)
n = len(a)    # Creates a varible interger at O(1)

for i in range(1, n+1): # steps n times at O(n)
    print(i)

# Time = 1 + 1 + n
# Reduces to O(n) as we drop the two constants, running in linear time'''




'''# 2. A Loop that runs 'n' times and nested in a loop that runs 'n' times. WHat is the time Complexity?

a = (1, 2, 3) # Creates a varible list at O(1)
n = len(a)    # Creates a varible interger at O(1)

def nested_loops(n):
    count = 0

    for i in range(n):        # outer loop: runs n times
        for j in range(n):    # inner loop: runs n times per outer pass
            count += 1        # runs n * n times in total
            print(f"outer_loop_i={i}, inner_loop_j={j}")

    return count

total = nested_loops(3)
print(f"The inner body ran {total} times")
# Running this loop using 3 runs 9 times double the work load at a O(n^2)'''




'''#3. An Algorithm that repeatdly halves a number until it reaches 1.
#   Starting from n how many steps, in Big-O?

n = int(input("Enter a number: "))  # O(1) for typical sizes
count = 0

while n > 1:        # runs about log2(n) times
    n = n // 2      # halve n
    count += 1
    print(n)

print(f'Steps in Big-O: {count}')
# Runs at O(Log n), using input of 100 it would be 6 steps. 50, 25, 12, 6, 3, 1'''



'''# 4. True or False

def guess():                              # Defining the function: O(1)
    n = int(input("Enter a number: "))    # Read and convert one number: O(1)*
    return n == 7                         # One comparison, then return True/False: O(1)

print(guess())                            # One function call and one print: O(1)

# Overall time complexity: O(1) + O(1) + O(1) = O(1), constant time
# *Assumes a normal-sized number. Converting a string of d digits
#  takes more work as d grows, and time waiting for the user isn't counted.'''