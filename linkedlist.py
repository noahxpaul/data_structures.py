class Node:
    """A single node in a linked list."""

    def __init__(self, value):
        self.value = value   # The data this node holds
        self.next = None     # Reference to the next node (None if this is the last)

    def __repr__(self):
        return f"Node({self.value})"
    
class LinkedList:
    """A singly linked list."""

    def __init__(self):
        self.head = None  # The list starts empty

    def insert_at_beginning(self, value):
        """Add a new node at the front of the list. O(1) time."""
        new_node = Node(value)
        new_node.next = self.head  # New node points to the old head
        self.head = new_node       # New node becomes the new head

    def insert_at_end(self, value):
        """Add a new node at the end of the list. O(n) time — must traverse to the end."""
        new_node = Node(value)
        if self.head is None:      # List is empty
            self.head = new_node
            return
        current = self.head
        while current.next:        # Walk to the last node
            current = current.next
        current.next = new_node    # Last node now points to the new node

    def search(self, target):
        """Find a value in the list. Returns True/False. O(n) time."""
        current = self.head
        while current:
            if current.value == target:
                return True
            current = current.next  # Follow the pointer to the next node
        return False

    def display(self):
        """Print the list in a readable format."""
        elements = []
        current = self.head
        while current:
            elements.append(str(current.value))
            current = current.next
        print(" -> ".join(elements) + " -> None")



#Assignment Part 1: Add these methods to the LinkedList class: def_delete(self, target), def reverse(self), and def to_list(self). 

    def delete(self, target):
        """Remove the first node with the given value. Return True if found, False if not."""
        current = self.head
        previous = None
        while current:
            if current.value == target:
                if previous:  # Deleting a middle or last node
                    previous.next = current.next
                else:         # Deleting the head node
                    self.head = current.next
                return True
            previous = current
            current = current.next
        return False  # Target not found  


    def length(self):
        """Return the number of nodes in the list. O(n) time."""
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count



    def to_list(self):
        """Convert the linked list to a Python list. Returns a list of values."""
        elements = []
        current = self.head
        while current:
            elements.append(current.value)
            current = current.next
        return elements 


ll = LinkedList()
for val in [10, 20, 30, 40, 50]:
    ll.insert_at_end(val)

ll.display()           # 10 -> 20 -> 30 -> 40 -> 50 -> None
print(ll.length())     # 5
ll.delete(30)
ll.display()           # 10 -> 20 -> 40 -> 50 -> None
print(ll.to_list())    # [10, 20, 40, 50]