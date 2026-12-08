from collections import deque

# Step 1: Define the Node - Each node holds a value and a pointer to the next node.
class Node:
    '''A single node in a linked list.'''
    
    def __init__(self, value):
        self.value = value      # The data this node holds
        self.next = None        # Reference to the next node (None if this is the last)
        
    def __repr__(self):
        return f"Node ({self.value})" 
    
# Step 2: Define the linked list - The linked list itself just needs to know where the chain starts, the head node.
class LinkedList:
    '''A singly linked list.'''
    
    def __init__(self):
        self.head = None        # The list starts empty.
        
    def insert_at_beginning(self, value):
        '''Adds a new note at the front of the list. O(1) Time. '''
        new_node = Node(value)
        new_node.next = self.head       # New Node points to the old head
        self.head = new_node        # New Node becomes the new head
        
    def insert_at_end(self, value):
        '''Add a new node at the end of the list. O(n) Time. Must traverse to the end.'''
        new_node = Node(value)
        if self.head is None:           # List empty
            self.head = new_node
            return 
        current = self.head
        while current.next:          # Walk to the last node
            current = current.next
        current.next = new_node         # Last node now point to the new node. 
        
    def search(self, target):
        '''Find a value in the list. Return True/False. O(n) Time.'''
        current = self.head
        while current:
            if current.value == target:       
                return True
            current = current.next      # Follow the point to the next node
        return False
    
    # === Exercise Part 1: ===
    def delete(self, target):
        '''Remove the first node with the given value. Return True if found, False if not.'''
        if self.head is None:       # Case 1: empty list
            return False
        
        if self.head.value == target:        # Case 2: Delete the head
            self.head = self.head.next
            return True
        
        current = self.head         # Case 3: Look one node ahead
        while current.next:
            if current.next.value == target:
                current.next = current.next.next        
                return True
            current = current.next
            
        return False    # Case 4: Return False if target not found.
   
    def length(self):
        '''Return the number of nodes in a list. O(n) Time.'''
        if self.head is None:
            return 0
        
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count

    def to_list(self):
        '''Convert the linked list to a Python list. Returns a list of values. O(n) Time.'''
        results = [] 
        current = self.head
        while current:
            results.append(current.value)
            current = current.next
        return results
    
    def display(self):
        '''Print the list in a readable format.'''
        elements = [] 
        current = self.head
        while current:
            elements.append(str(current.value))
            current = current.next
        print("->".join(elements) + "-> None")
        
    # === Exercise Part 2: === 
    def is_balanced(self, text):
        '''Return True if all brackets in text are properly matched.
        Handles: (), [], {}
        '''
        stack = []
        mapping = {")": "(", "}": "{", "]": "["}
        for char in text:
            if char in mapping:
                if not stack or stack[-1] != mapping[char]:
                    return False
                stack.pop()
            elif char in mapping.values():
                stack.append(char)
        return not stack

# === Part 3: Queue Task Processor ===
class TaskProcessor:
    def __init__(self):
        self.queue = deque()

    def add_task(self, name):
        self.queue.append(name)
        return self.queue
    
    def process_next(self):
        if self.queue is None or not self.queue:
            return None
        return self.queue.popleft()

# Step 3: Test - create a list and add some values
'''Notice how insert_at_beginning is O(1) you just update two pointers. 
But insert_at_end is O(n) you have to walk the entire chain to find the last node.
'''
my_list = LinkedList()
my_list.insert_at_beginning(3)
my_list.insert_at_beginning(2)
my_list.insert_at_beginning(1)
my_list.insert_at_end(4)

my_list.display()

print(my_list.search(3)) 
print(my_list.search(432)) 
    
 
# A stack is just a list where you use append() and pop()
stack = []

stack.append("page_1")
stack.append("page_2")
stack.append("page_3")

print(stack)

back = stack.pop()
print(back)
print(stack) 

queue = deque()

queue.append("customer_1")
queue.append("customer_2")
queue.append("customer_3")

print(queue)

served = queue.popleft()        # Dequeue: serve the first customer
print(served)
print(queue)

'''
Why deque instead of a regular list? 
With a regular list, list.pop(0) is O(n) it shifts every remaining element one position. 
deque.popleft() is O(1). For a queue with thousands of items, this difference matters.
'''
        
# === Exercise Part 1: Test methods: ====
ll = LinkedList()
for val in [10, 20, 30, 40, 50]:
    ll.insert_at_end(val)
    
print("="*40)
print("Part 1: Test Methods".center(40))
print(f"="*40)

ll.display()
print(ll.length())
ll.delete(30)
ll.display() 
print(ll.to_list())

# === Exercise Part 2: Test Methods: ====
print("="*40)
print("Part 2: Test Methods".center(40))
print(f"="*40)
print(ll.is_balanced("()"))           # True
print(ll.is_balanced("({[]})"))       # True
print(ll.is_balanced("(]"))           # False
print(ll.is_balanced("([)]"))         # False
print(ll.is_balanced("hello (world)")) # True

