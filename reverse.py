class node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Linked:
    def __init__(self):
        self.head = None

    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    def reverse(self):
        prev = None
        current = self.head

        while current:
            nxt=current.next
            current.next=prev
            prev=current
            current=nxt
        self.head=prev

# create nodes
n1 = node(34)
n2 = node(67)
n3 = node(98)

# link nodes
n1.next = n2
n2.next = n3

# create linked list
l1 = Linked()
l1.head = n1   # ⭐ VERY IMPORTANT
l1.reverse()
l1.display()

"""
Step 1 (34)
nxt = [67]
[34].next = None
prev = [34]
current = [67]

[34] → None     [67] → [96] → None

Step 2 (67)
nxt = [96]
[67].next = [34]
prev = [67]
current = [96]

[67] → [34] → None     [96] → None

Step 3 (96)
nxt = None
[96].next = [67]
prev = [96]
current = None

[96] → [67] → [34] → None

Fix head
head = prev
"""