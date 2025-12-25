#This is problem 1
# Node class
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
    
n1=node(34)
n2=node(67)
n3=node(98)

n1.next=n2
n2.next=n3

current=n1
while current:
    print(current.data,end="->")   #Because data exists inside node.
    current=current.next      #temp.next = temp → node points to itself, causes infinite loop
print(None)
        