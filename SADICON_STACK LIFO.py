# ============================================================
#   Stack (LIFO) Implementation in Python 🐍
# ------------------------------------------------------------
#   Student Name   : Jhane Rose U. Sadicon
#   Course/Major   : BSIT-GD, 2nd Year
#   Subject        : Data Structures - LAB_9306AY-125
#   Professor      : Dr. Luvim M. Eusebio
# ============================================================

# ---------- Creating an Empty Stack ----------
stack = []


# ---------- Pushing Elements onto the Stack ----------
stack.append(10)   # Push 10
stack.append(20)   # Push 20
stack.append(30)   # Push 30

print("Current Stack:", stack)


# ---------- Popping the Top Element ----------
top = stack.pop()               # Removes the last element (LIFO)
print("Popped:", top)
print("Stack after pop:", stack)


# ---------- Peeking at the Top Element ----------
if stack:
    print("Top element:", stack[-1])   # Last element in the list
else:
    print("Stack is empty")
