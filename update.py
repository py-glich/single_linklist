# Problem 6: Linked List with Update
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def display(self):
        current = self.head
        while current:
            next_id = id(current.next) if current.next else None
            print(f"[{current.data} | {next_id}] -> ", end="")
            current = current.next
        print("None")

    def update_value(self, target):
        current = self.head
        while current:
            if current.data == target:
                new_val = int(input(f"Enter new value to replace {target}: "))
                current.data = new_val
                return True  # Updated successfully
            current = current.next
        return False  # Target not found



# ------------------- Example Usage -------------------
# Manually creating the linked list
ll = LinkedList()
n1 = Node(5)
n2 = Node(10)
n3 = Node(20)
n4 = Node(30)

ll.head = n1
n1.next = n2
n2.next = n3
n3.next = n4

# Display the original list
print("Original list:")
ll.display()

# Update a value
target = int(input("Enter a value to update in the linked list: "))
if ll.update_value(target):
    print("Value updated successfully.")
else:
    print("Value not found.")

# Display the updated list
print("Updated list:")
ll.display()
