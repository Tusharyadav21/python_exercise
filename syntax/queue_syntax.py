# Python Queue (FIFO) Syntax Cheat Sheet for Interviews
from collections import deque

# 1. INITIALIZATION (Using collections.deque for efficient O(1) removals)
queue = deque([1, 2, 3])
empty_queue = deque()

# 2. ENQUEUE (Append (Add to Back))
queue.append(4)          # O(1) - [1, 2, 3, 4]
queue.append(5)          # O(1) - [1, 2, 3, 4, 5]

# 3. DEQUEUE (Popleft (Remove from Front))
front_item = queue.popleft() # O(1) - Removes and returns 1
# To handle empty queue:
if queue:
    item = queue.popleft()
else:
    print("Queue is empty!")

# 4. FRONT (Read Front)
if queue:
    front_val = queue[0]  # O(1) - Just look at the first item (3)
    print(f"Front value is: {front_val}")

# 5. ITERATION (Front to Back)
for item in queue:
    print(item)

# 6. SEARCH & ACCESS
size = len(queue)         # O(1) - Number of elements
is_empty = not queue     # O(1) - Common check

# 7. ROTATE (Additional deque feature)
# queue.rotate(1)          # O(k) - Rotates the queue k steps to the right

print("Final Queue State:", list(queue))
