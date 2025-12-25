# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Linked List class
class LinkedList:
    def __init__(self):
        self.head = None

    # Display the linked list
    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    # Search function
    def search(self, target):
        current = self.head
        position = 1   # positions start from 1

        while current is not None:
            if current.data == target:
                return position
            current=current.next
            position+=1
        return -1



# ---------- MAIN CODE ----------

# Create linked list
ll = LinkedList()

# Create nodes
n1 = Node(5)
n2 = Node(10)
n3 = Node(20)
n4 = Node(30)

# Link nodes
ll.head = n1
n1.next = n2
n2.next = n3
n3.next = n4

# Display list
print("Linked List:")
ll.display()

# Take input from user
target = int(input("Enter value to search: "))

# Search value
pos = ll.search(target)

# Output result
if pos != -1:
    print(f"Value {target} found at position {pos}")
else:
    print(f"Value {target} not found in the list")

