#This is problem 4
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    # Insert node at a specific position
    def insert_at_position(self, data, pos):
        new_node = Node(data)

        # If list is empty or position is 1, insert at beginning
        if self.head is None or pos==1:
            current=self.head
            new_node.next=self.head
            self.head=new_node
            return  # return skip error
        
        current=self.head
        t=1
        while t<pos-1 and current.next:
            current=current.next
            t+=1  #loop run further
        
        new_node.next=current.next
        current.next=new_node
    # Display linked list
    def display(self):
        current = self.head
        while current: 
            print(current.data, end=" -> ")
            current = current.next
        print("None")


# -------- Example Usage --------
ll = LinkedList()
ll.insert_at_position(10, 3)  # insert 10 at position 1
ll.insert_at_position(30, 2)
ll.insert_at_position(40, 1) # insert 5 at position 1

ll.display()
