"""
1.	Adding Students:
Whenever a new student enrolls, their details (ID and name) should be added to the list.
2.	Removing Students:
If a student drops the course, their details should be removed from the list
3.	Searching for a Student:
Instructors or administrators should be able to search for a student by their ID to check enrollment status.
4.	Displaying All Students:
At any point, the system should be able to display the complete list of enrolled students.
5.	Additional Operations:
•	Insert a student at the beginning (for priority enrollment).
•	Insert a student at a specific position (e.g., after a certain student).
•	Reverse the list (to view the students in reverse enrollment order).
"""
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class LinkedList:
    def __init__(self):
        self.head=None
        
    def display(self):
        current=self.head
        while current:
            print(current.data,end="->")
            current=current.next
        print(None)

    def delet(self, pos_delet):
        if self.head is None:
            return

    # delete first node
        if pos_delet == 1:
            self.head = self.head.next
            return

        current = self.head
        t = 1

        while current.next and t < pos_delet - 1:
            current = current.next
            t += 1

        if current.next:
            current.next = current.next.next # mistake 👉 You replaced current.next (a node reference) with current.next.data (a value), breaking the linked list structure.
        
    def search(self,target):
        current=self.head
        pos=1
        while current is not None:
            if current.data==target:
                return pos
            current=current.next
            pos+=1
        return -1
    

        
    def Insert(self,data,pos): 
        new_Node=Node(data) 
        if self.head is None or pos==1: 
            current=self.head 
            new_Node.next=self.head 
            self.head=new_Node 
            return 
        if pos is not None: 
            current=self.head 
            t=1 
            while t<=pos-1 and current.next:#Because or lets the loop run even when current.next is None, causing an error, while and stops the loop safely. 
                current=current.next 
                t+=1 
                new_Node.next=current.next 
                current.next=new_Node 
                return 
        if data<self.head.data: 
            new_Node.next=self.head 
            self.head=new_Node 
            return 
            current=self.head 
            while current.next and current.next.data<=data: 
                current = current.next 
            new_Node.next=current.next 
            current.next=new_Node


l1=LinkedList()
l1.Insert(57,1)
l1.Insert(12,2)
l1.Insert(226,3)
l1.delet(2)
l1.display()

target = int(input("Enter value to search: "))

position = l1.search(target)
# Output res
if position != -1:
    print(f"Value {target} found at position {position}")
        
else:
    print(f"Value {target} not found in the list")