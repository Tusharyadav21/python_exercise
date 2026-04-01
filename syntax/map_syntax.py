# Python Map (Dictionary) Syntax Cheat Sheet for Interviews

# 1. INITIALIZATION
my_map = {"a": 1, "b": 2, "c": 3}
empty_map = {}
from_pairs = dict([("a", 1), ("b", 2)])  # Using dict constructor

# 2. CREATE / APPEND (Upsert)
my_map["d"] = 4            # O(1) - Standard assignment
my_map.update({"e": 5})     # O(k) - Batch update with multiple items
my_map.setdefault("f", 6)   # O(1) - Sets "f" to 6 only if "f" isn't present

# 3. DELETE / REMOVE
val = my_map.pop("a")       # O(1) - Removes key "a" and returns its value (1)
del my_map["b"]             # O(1) - Removes key "b", raises KeyError if not found
item = my_map.popitem()     # O(1) - Removes and returns the LAST inserted (key, value) pair (tuple)
my_map.clear()              # O(n) - Removes all key-value pairs

# 4. ITERATION
my_map = {"a": 1, "b": 2, "c": 3}

# Iterating over Keys (default)
for key in my_map:
    print(key)

# Iterating over Values
for val in my_map.values():
    print(val)

# Iterating over both (Key-Value pairs)
for key, val in my_map.items():
    print(f"{key} -> {val}")

# Dictionary Comprehension (Transformation)
squared_map = {k: v**2 for k, v in my_map.items() if v > 1}

# 5. SEARCH & ACCESS
val = my_map.get("a", 0)    # O(1) - Returns value of "a" or 0 if "a" is missing (Safe Access)
exists = "b" in my_map       # O(1) - Fast lookup
all_keys = list(my_map.keys()) # O(n) - Get all keys as a list

# 6. SORTING (Map itself is unordered, but results can be sorted)
sorted_keys = sorted(my_map.keys()) # Sorts keys alphabetically
sorted_by_val = sorted(my_map.items(), key=lambda x: x[1]) # Sorts items by value

print("Current Map State:", my_map)
