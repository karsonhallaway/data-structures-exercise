from collections import deque

# Step 1: Define the Node - Each node holds a value and pointers to the next and previous nodes.
class Node:
    '''A single node in a doubly linked list.'''
    
    def __init__(self, value):
        self.value = value      # The data this node holds
        self.next = None        # Reference to the next node (None if this is the last)
        self.prev = None        # Reference to the previous node (None if this is the first)
        
    def __repr__(self):
        return f"Node ({self.value})" 
    
# Step 2: Define the linked list - The linked list keeps track of both ends of the chain, the head and tail nodes.
class LinkedList:
    '''A doubly linked list.'''
    
    def __init__(self):
        self.head = None        # The list starts empty.
        self.tail = None
        
    def insert_at_beginning(self, value):
        '''Adds a new note at the front of the list. O(1) Time. '''
        new_node = Node(value)
        new_node.next = self.head       # New Node points to the old head
        if self.head is None:           # List empty: New Node is also the tail
            self.tail = new_node
        else:
            self.head.prev = new_node   # Old head points back to New Node
        self.head = new_node        # New Node becomes the new head
        
    def insert_at_end(self, value):
        '''Add a new node at the end of the list. O(1) Time. The tail pointer avoids traversal.'''
        new_node = Node(value)
        if self.tail is None:           # List empty
            self.head = new_node
            self.tail = new_node
            return 
        new_node.prev = self.tail       # New Node points back to the old tail
        self.tail.next = new_node       # Old tail now points to the new node.
        self.tail = new_node            # New Node becomes the new tail
        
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
        current = self.head
        while current:
            if current.value == target:
                if current.prev:                        # Skip over current going forward
                    current.prev.next = current.next
                else:                                   # Deleting the head
                    self.head = current.next
                    
                if current.next:                        # Skip over current going backward
                    current.next.prev = current.prev
                else:                                   # Deleting the tail
                    self.tail = current.prev
                return True
            current = current.next
            
        return False    # Target not found (or list empty).
   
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
        
    def display_reverse(self):
        '''Print the list from tail to head by following prev pointers. O(n) Time.'''
        current = self.tail
        while current:
            print(current.value, end="->")
            current = current.prev
        print(" None")
        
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
'''Notice how insert_at_beginning and insert_at_end are both O(1): you just update a few pointers.
Without a tail pointer, insert_at_end would be O(n), walking the entire chain to find the last node.
'''
my_list = LinkedList()
my_list.insert_at_beginning(3)
my_list.insert_at_beginning(2)
my_list.insert_at_beginning(1)
my_list.insert_at_end(4)

my_list.display()
my_list.display_reverse()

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
ll.display_reverse()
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

