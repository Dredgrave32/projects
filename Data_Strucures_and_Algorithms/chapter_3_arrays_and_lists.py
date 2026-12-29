'''# A python list is a Dynamic Array

# A linked List node only needs two things: a value and a pointer to the next node

# Linked List build out

class Node: # Creates a Class for a new object called Node
    def __int__(self, value): # intualizes the function passing teh fuction as self and the value under it arguments
        self.value = value
        self.next = None # Set the next pointer to None to facilitate an empty linked link

# inserts to the front - O(1)

def push_front(head, value):
    new_node = Node.value    # creates a new node using the node class and assigning it the value paramenter
    new_node.next = head     # Sets the next pointer to the old head value
    return new_node          # Returns the new node as teh head

# Finds the i-th value, O(n) - Slow due to have to walk the whole chain
def get(head, i): # Passes the head node as head, and the number of teh list as i
    current = head # sets the start point as the head node
    for _ in range(i):
        current = current.next # moves the pointer by 1 for each intiration
    return current.value # Returns the value of the node it finds'''

#----------------------------------------------------PRACTICE--------------------------------------------------------------------

# QUESTION 1
# You have a dynamic array of 1 mil items and you read a[500000]. What is the cost
#   The cost is O(1) as dynamic arrays have continious storage and runs in constant time. Random access does not care about size

# QUESTION 2
# You insert a new value at teh very front of an array of n items. What is the cost and why?
#   The cost is O(n) cause an array has to shift every item once for a total of n times to make a gap to insert

# QUESTION 3
# You have a Linked List and you want the 900th element. What is the cost and why?
#   The Cost is O(n) Linked List has to traverse the list 900 times (n times) to find the 900th element

# QUESTION 4
# A dynamic Array doubles it capacty when full. You append n items to an empty one. What is the total cost of all n appends,
# and the amortized cost of each?
#   The cost of all the appends is O(n) total when it doubles, but the Amortized cost is O(1) due to the doubling
#   being so infrequent

# QUESTION 5 - JUDGEMENT CALL
# You are storing a plylist where users constantly add and remove songs at teh top of the queue,
# but rarely jump to a specific position. Array or linked list?
#   I would use a linked List as the strength of them is front and back removal used in queues

