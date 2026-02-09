"""
Time Based Key Value Store

Design a time-based key-value data structure that can store multiple values for 
the same key at different time stamps and retrieve the key's value at a certain timestamp.
Implement the TimeMap class:
- TimeMap() Initializes the object.
- void set(String key, String value, int timestamp) Stores the key key with the value value at the given time timestamp.
- String get(String key, int timestamp) Returns a value such that set was called previously, with timestamp_prev <= timestamp. 
  If there are multiple such values, it returns the value associated with the largest timestamp_prev. 
  If there are no values, it returns "".

Example 1:
Input
["TimeMap", "set", "get", "get", "set", "get", "get"]
[[], ["foo", "bar", 1], ["foo", 1], ["foo", 3], ["foo", "bar2", 4], ["foo", 4], ["foo", 5]]
Output
[null, null, "bar", "bar", null, "bar2", "bar2"]
"""

class TimeMap:
    def __init__(self):
        # Implement your solution here
        pass

    def set(self, key: str, value: str, timestamp: int) -> None:
        # Implement your solution here
        pass

    def get(self, key: str, timestamp: int) -> str:
        # Implement your solution here
        pass

# Test Cases
if __name__ == "__main__":
    timeMap = TimeMap()
    print("Action: set('foo', 'bar', 1)")
    timeMap.set("foo", "bar", 1)
    print(f"get('foo', 1): '{timeMap.get('foo', 1)}' | Expected: 'bar'")
    print(f"get('foo', 3): '{timeMap.get('foo', 3)}' | Expected: 'bar'")
    
    print("Action: set('foo', 'bar2', 4)")
    timeMap.set("foo", "bar2", 4)
    print(f"get('foo', 4): '{timeMap.get('foo', 4)}' | Expected: 'bar2'")
    print(f"get('foo', 5): '{timeMap.get('foo', 5)}' | Expected: 'bar2'")

    print("\nTests completed!")
