class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Linked:
    def __init__(self):
        self.head = None

    # 🔹 Sorted insert function (changed)
    def insert_sort(self, data):
        new_node = Node(data)

        if  self.head is None or data <= self.head.data:
            new_node.next=self.head
            self.head=new_node
            return
        current=self.head
        while current.next is not None and current.next.data <= data:  
            current = current.next
        new_node.next=current.next
        current.next=new_node


    def display(self):
        current = self.head
        while current:
            print(current.data, end="->")
            current = current.next
        print(None)


# Testing
l1 = Linked()
l1.insert_sort(23)
l1.insert_sort(67)
l1.insert_sort(23)
l1.insert_sort(10)
l1.insert_sort(50)

l1.display()

"""

Case 1: current.next is None
current.next is not None   ❌ False


Python STOPS immediately.
It DOES NOT check:

current.next.data <= data


So NO ERROR happens ✅

--------------------------------------------------------------------------------------------------------------------
Perfect 👍
I’ll **reuse the SAME example** and now I’ll **explicitly tell you the value of each variable** (`self.head`, `self.head.data`, `current`, etc.) **at every step**, separately and clearly.

---

## 🧩 Code we are explaining (unchanged)

```python
def insert_sort(self, data):
    new_node = Node(data)

    if self.head is None or data <= self.head.data:
        new_node.next = self.head
        self.head = new_node
        return

    current = self.head
    while current.next is not None and current.next.data < data:
        current = current.next

    new_node.next = current.next
    current.next = new_node
```

---

## 🧱 Starting linked list (sorted)

```
HEAD
 ↓
[10] → [20] → [40] → None
```

We insert **30**.

---

# 🪜 STEP 1 — Create new node

```python
new_node = Node(30)
```

### Visual

```
[30] → None
```

### Variable values

* `new_node.data = 30`
* `new_node.next = None`
* `self.head → [10]`

---

# 🪜 STEP 2 — IF condition

```python
if self.head is None or data <= self.head.data:
```

### Check values

* `self.head = Node(10)`
* `self.head.data = 10`
* `data = 30`

### Condition check

* `self.head is None` ❌
* `30 <= 10` ❌

➡ IF **does not run**

---

# 🪜 STEP 3 — Assign current

```python
current = self.head
```

### Visual

```
current
 ↓
[10] → [20] → [40] → None
```

### Variable values

* `current = Node(10)`
* `current.data = 10`
* `current.next = Node(20)`

---

# 🪜 STEP 4 — While loop (first check)

```python
while current.next is not None and current.next.data < data:
```

### Check values

* `current.next.data = 20`
* `data = 30`

### Condition

* `current.next is not None` ✅
* `20 < 30` ✅

➡ Loop runs

---

## Move current

```python
current = current.next
```

### Visual

```
[10] → [20] → [40]
         ↑
      current
```

### Variable values

* `current = Node(20)`
* `current.data = 20`
* `current.next = Node(40)`

---

# 🪜 STEP 5 — While loop (second check)

### Check values

* `current.next.data = 40`
* `data = 30`

### Condition

* `40 < 30` ❌

➡ Stop loop

---

# 🪜 STEP 6 — Attach new node (two links)

### Line 1

```python
new_node.next = current.next
```

### Visual

```
[30] → [40] → None
```

### Variable values

* `new_node.next = Node(40)`

---

### Line 2

```python
current.next = new_node
```

### Visual

```
HEAD
 ↓
[10] → [20] → [30] → [40] → None
```

### Variable values

* `current = Node(20)`
* `current.next = Node(30)`

---

## 🧠 FINAL VARIABLE SNAPSHOT

* `self.head.data = 10`
* `self.head.next.data = 20`
* `current.data = 20`
* `current.next.data = 30`
* `new_node.data = 30`
* `new_node.next.data = 40`

---

## 🧸 Kid-level rule ⭐

> `head` never moves
> `current` walks
> new node fits in between

If you want, next I can:

* do **same table for inserting 5**
* or show **what breaks if order is wrong**
* or explain **memory arrows (addresses)**

"""
