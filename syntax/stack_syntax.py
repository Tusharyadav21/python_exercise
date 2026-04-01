# Python Stack (LIFO) Syntax Cheat Sheet for Interviews

# 1. INITIALIZATION (Using standard List)
stack = [1, 2, 3]
empty_stack = []

# 2. PUSH (Append to End)
stack.append(4)            # O(1) - [1, 2, 3, 4]
stack.append(5)            # O(1) - [1, 2, 3, 4, 5]

# 3. POP (Remove from End)
top_item = stack.pop()     # O(1) - Removes and returns 5
# To handle empty stack:
if stack:
    item = stack.pop()
else:
    print("Stack is empty!")

# 4. PEEK (Read Top)
if stack:
    top_val = stack[-1]    # O(1) - Just look at the last item (4)
    print(f"Top value is: {top_val}")

# 5. ITERATION (Bottom to Top)
for item in stack:
    print(item)

# 6. ITERATION (Top to Bottom)
for item in reversed(stack):
    print(item)

# 7. SEARCH & ACCESS
is_empty = len(stack) == 0 # O(1) - Common check
size = len(stack)          # O(1) - Number of elements
contains_val = 2 in stack  # O(n) - Use sparingly in interview if it should be LIFO

print("Final Stack State:", stack)
