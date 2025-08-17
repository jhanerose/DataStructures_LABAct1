# ============================================================
#   Singly Linked List Implementation in Python 🐍
# ------------------------------------------------------------
#   Student Name   : Jhane Rose U. Sadicon
#   Course/Major   : BSIT-GD , 2nd Year
#   Subject        : Data Structures - LAB_9306AY-125
#   Professor      : Dr. Luvim M. Eusebio
# ============================================================

class Node:
    def __init__(self, data):
        # Each node contains data and a pointer to the next node
        self.data = data
        self.next = None


# ---------- Creating Linked List Nodes ----------
head = Node(10)     # First node (Head)
second = Node(20)   # Second node
third = Node(30)    # Third node


# ---------- Linking the Nodes ----------
head.next = second  # Head points to second
second.next = third # Second points to third


# ---------- Traversing the Linked List ----------
current = head
while current is not None:
    print(current.data, end=" -> ")  # Print data with arrow
    current = current.next

print("None")  # End of linked list
