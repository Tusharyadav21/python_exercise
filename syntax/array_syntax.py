# Python Array (List) Syntax Cheat Sheet for Interviews

# 1. INITIALIZATION
arr = [1, 2, 3]
empty_arr = []
fixed_size = [0] * 5  # [0, 0, 0, 0, 0]

# 2. APPEND / INSERT (Create)
arr.append(4)          # O(1) - [1, 2, 3, 4]
arr.insert(0, 0)       # O(n) - Inserts 0 at index 0: [0, 1, 2, 3, 4]
arr.extend([5, 6])     # O(k) - [0, 1, 2, 3, 4, 5, 6]

# 3. DELETE / REMOVE
last_item = arr.pop()      # O(1) - Removes and returns last item (6)
first_item = arr.pop(0)    # O(n) - Removes and returns item at index 0 (0)
arr.remove(3)              # O(n) - Removes first occurrence of value 3
del arr[1]                 # O(n) - Removes item at index 1

# 4. ITERATION
# Basic loop
for item in arr:
    print(item)

# Iterate with Index
for i, item in enumerate(arr):
    print(f"Index {i}: {item}")

# Iterate in Reverse
for item in reversed(arr):
    print(item)

# List Comprehension (Fast iteration/transformation)
squared = [x**2 for x in arr]

# 5. SEARCH & ACCESS
val = arr[1]               # O(1) - Access by index
exists = 2 in arr          # O(n) - Check if value exists
index = arr.index(2)       # O(n) - Find index of value

# 6. SLICING
sub_arr = arr[1:3]         # [start:end] - end is exclusive

print("Final Array:", arr)
