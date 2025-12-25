class node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Linked:
    def __init__(self):
        self.head=None
    
    def insert_first(self,data):
        new_node=node(data)     #Step 1: Create a new node (box) with the given value
        new_node.next=self.head   #Step 2: New node points to the old first node
        self.head=new_node      #Step 3: Make the new node the head (leader)
    
    def display(self):
        current=self.head
        while current:
            print(current.data,end="->")
            current=current.next
        print(None)

l1=Linked()
l1.insert_first(23)
l1.insert_first(67)
l1.insert_first(23)
l1.display()