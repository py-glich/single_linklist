class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at the end
    def insert_last(self, data):
        new_node = Node(data)
        if self.head is None:
            new_node.next=self.head
            self.head=new_node

        else:
            current=self.head
            while current.next:
                current=current.next
            current.next=new_node

    # Display linked list
    def display(self):
        current = self.head
        while current:
            next_id = id(current.next) if current.next else None
            print(f"[{current.data} | {next_id}] -> ", end="")
            current = current.next
        print("None")


# -------- Example Usage --------
ll = LinkedList()
ll.insert_last(10)
ll.insert_last(20)
ll.insert_last(30)
ll.insert_last(40)

ll.display()


"https://chatgpt.com/share/6946bc23-3e84-800d-974a-4f95cd83e343"
"""
Great 😊
Now let’s **add 30**, **slowly**, **step by step**, like before.

---

## 
Got it 👍
You want **the SAME explanation**, **but also the exact value stored in each variable at every step**.
Here it is — **clean, simple, and explicit**.

---

## 🧠 Current list (before calling function)

```
HEAD
 ↓
[10] → [20] → None
```

### Variable values

* `self.head` → Node(10)
* `self.head.data = 10`
* `self.head.next.data = 20`

---

## ➕ Function call

```python
insert_last(30)
```

---

## 🪜 STEP 1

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
* `self.head.data = 10`

---

## 🪜 STEP 2

```python
if self.head is None:
```

### Check values

* `self.head = Node(10)`
* `self.head is None` ❌

➡ Go to `else`

---

## 🪜 STEP 3

```python
current = self.head
```

### Visual

```
current
 ↓
[10] → [20] → None
```

### Variable values

* `current = Node(10)`
* `current.data = 10`
* `current.next = Node(20)`

---

## 🪜 STEP 4 (while loop – first check)

```python
while current.next:
```

### Check values

* `current.next = Node(20)`
* `current.next is not None` ✅

➡ Move

```python
current = current.next
```

### Visual

```
[10] → [20] → None
         ↑
      current
```

### Variable values

* `current = Node(20)`
* `current.data = 20`
* `current.next = None`

---

## 🪜 STEP 5 (while loop – second check)

```python
while current.next:
```

### Check values

* `current.next = None`
* Condition ❌

➡ Stop loop

---

## 🪜 STEP 6

```python
current.next = new_node
```

### What happens

* Node(20).next now points to Node(30)

### Visual

```
HEAD
 ↓
[10] → [20] → [30] → None
```

### Variable values

* `current.data = 20`
* `current.next.data = 30`
* `new_node.data = 30`
* `new_node.next = None`

---

## 🧠 FINAL VARIABLE SNAPSHOT

| Variable              | Value |
| --------------------- | ----- |
| `self.head.data`      | 10    |
| `self.head.next.data` | 20    |
| `current.data`        | 20    |
| `current.next.data`   | 30    |
| `new_node.data`       | 30    |

---

## 🧸 Kid rule ⭐

> `current` walks,
> `.next` connects,
> `head` stays same.

If you want, next I can:

* add **40** with same table
* show **memory arrows**
* or explain **why `current = new_node` is wrong**

"""