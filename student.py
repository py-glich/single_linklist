class Node:
    def __init__(self, sid, name):
        self.sid = sid
        self.name = name
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Display all students
    def display(self):
        current = self.head
        while current:
            print(f"[{current.sid} - {current.name}]", end=" -> ")
            current = current.next
        print("None")

    # Insert at beginning or specific position
    def Insert(self, sid, name, pos):
        new_Node = Node(sid, name)

        if self.head is None or pos == 1:
            new_Node.next = self.head
            self.head = new_Node
            return

        current = self.head
        t = 1
        while current.next and t < pos - 1:
            current = current.next
            t += 1

        new_Node.next = current.next
        current.next = new_Node

    # Delete student by position
    def delet(self, pos_delet):
        if self.head is None:
            return

        if pos_delet == 1:
            self.head = self.head.next
            return

        current = self.head
        t = 1
        while current.next and t < pos_delet - 1:
            current = current.next
            t += 1

        if current.next:
            current.next = current.next.next

    # Search student by ID
    def search(self, sid):
        current = self.head
        pos = 1
        while current:
            if current.sid == sid:
                return pos
            current = current.next
            pos += 1
        return -1

    # Reverse the list
    def reverse(self):
        prev = None
        current = self.head
        while current:
            nxt = current.next   
            current.next = prev #[10].next = None
            prev = current      #prev = current |❌ arrow nahi badalta | ✅ sirf pointer shift hota hai
            current = nxt       
        self.head = prev       
l1 = LinkedList()

# Enroll students
l1.Insert(101, "Ali", 1)
l1.Insert(102, "Sara", 2)
l1.Insert(103, "Ahmed", 3)

# Display students
l1.display()

# Search student
target = int(input("Enter student ID to search: "))
position = l1.search(target)

if position != -1:
    print(f"Student with ID {target} found at position {position}")
else:
    print(f"Student with ID {target} not found")

# Remove a student
l1.delet(2)

# Priority enrollment
l1.Insert(104, "Zain", 1)

# Display updated list
l1.display()

# Reverse enrollment order
l1.reverse()
print("Reversed List:")
l1.display()
