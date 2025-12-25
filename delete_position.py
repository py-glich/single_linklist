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
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    def delete_at_position(self, pos):
        # Case 1: Invalid position
        if pos<=0:
            print("invalid")
        
        if pos==1:
            self.head=self.head.next
            return
        current=self.head
        t=1

        while current.next is not None and t<=pos-1:
            current=current.next
            t+=1

        if current.next is None:
            print("Position exceeds list length")
            return

        current.next = current.next.next

# Create linked list
ll = LinkedList()


n1 = Node(5)
n2 = Node(10)
n3 = Node(20)
n4 = Node(30)

ll.head = n1
n1.next = n2
n2.next = n3
n3.next = n4


print("Original list:")
ll.display()

ll.delete_at_position(1)
print("After deleting position 1:")
ll.display()

ll.delete_at_position(2)
print("After deleting position 2:")
ll.display()

ll.delete_at_position(5)
print("After deleting position 5:")
ll.display()
