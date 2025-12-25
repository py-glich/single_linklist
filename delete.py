class node:
    def __init__(self,data):
        self.data=data
        self.next=None

class Linked:
    def __init__(self):
        self.head=None

    def display(self):
        current=self.head
        while current:
            print(current.data,end="->")
            current=current.next
        print("None")
    
    def delet(self,data):
        current = self.head
        prev = None

        while current:
            if current.data == data:
                if prev is None:              # 🔹 deleting head
                    self.head = current.next
                else:
                    prev.next = current.next # 🔹 fix link
                return
            prev = current
            current = current.next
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

l1.delet(98)
l1.display()