# A stack is just a list where you only use append() and pop()
stack = []

stack.append("Pancake 1")    # Push: visit page 1
stack.append("Pancake 2")    # Push: visit page 2
stack.append("Pancake 3")    # Push: visit page 3

print("\n== Stacks ==")
print("Stack:", stack)               # ['page_1', 'page_2', 'page_3']

back = stack.pop()         # Pop: go back
print("Went back to:", back)                # 'page_3' — the most recent page
print("Stack now:", stack)               # ['page_1', 'page_2']





#QUEUES

from collections import deque

queue = deque()

queue.append("Customer 1")   # Enqueue: customer 1 joins the line
queue.append("Customer 2")   # Enqueue: customer 2 joins the line
queue.append("Customer 3")   # Enqueue: customer 3 joins the line

print("\n== Queues ==")
print("Queue:", list(queue))                  # deque(['customer_1', 'customer_2', 'customer_3'])

served = queue.popleft()      # Dequeue: serve the first customer
print("Served:", served)                 # 'customer_1' — first in, first out
print("Queue now:", list(queue))                  # deque(['customer_2', 'customer_3'])


# Assignment Part 2: Write a function that checks whether a string of brackets is properly balanced using a stack. 

def is_balanced(text):
    """Return True if all brackets in text are properly matched.
    Handles: (), [], {}
    """
    # Your code here
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}

    for char in text:
        if char in '([{':
            stack.append(char)
        elif char in ')]}':
            if not stack or stack.pop() != pairs[char]:
                return False

    return not stack

# Tests:
print("\n== Bracket Validator ==")
print(is_balanced("()"))           # True
print(is_balanced("({[]})"))       # True
print(is_balanced("(]"))           # False
print(is_balanced("([)]"))         # False
print(is_balanced("hello (world)")) # True



# Assignment Part 3: Using collections.deque, simulate a simple task processor. Write a TaskProcessor class with add_task(name) and process_next() methods. process_next() should return the oldest unprocessed task (FIFO) or None if empty.


class TaskProcessor:
    def __init__(self):
        self.tasks = deque()

    def add_task(self, name):
        """Add a new task to the processor."""
        self.tasks.append(name)

    def process_next(self):
        """Process the next task in the queue. Return the task name or None if no tasks."""
        if self.tasks:
            return self.tasks.popleft()
        return None

# Tests:
print("\n== Task Processor ==")
processor = TaskProcessor()
processor.add_task("Wash dishes")
processor.add_task("Do laundry")
print(processor.process_next())  # "Wash dishes"
print(processor.process_next())  # "Do laundry"
print(processor.process_next())  # None (no more tasks)     


