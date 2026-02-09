"""
Min Stack

Design a stack that supports push, pop, top, and retrieving the minimum element in constant time.
Implement the MinStack class:
- MinStack() initializes the stack object.
- void push(int val) pushes the element val onto the stack.
- void pop() removes the element on the top of the stack.
- int top() gets the top element of the stack.
- int getMin() retrieves the minimum element in the stack.
You must implement a solution with O(1) time complexity for each function.

Example 1:
Input
["MinStack","push","push","push","getMin","pop","top","getMin"]
[[],[-2],[0],[-3],[],[],[],[]]

Output
[null,null,null,null,-3,null,0,-2]
"""

class MinStack:
    def __init__(self):
        # Implement your solution here
        pass

    def push(self, val: int) -> None:
        # Implement your solution here
        pass

    def pop(self) -> None:
        # Implement your solution here
        pass

    def top(self) -> int:
        # Implement your solution here
        pass

    def getMin(self) -> int:
        # Implement your solution here
        pass

# Test Cases
if __name__ == "__main__":
    minStack = MinStack()
    print("Action: push(-2)")
    minStack.push(-2)
    print("Action: push(0)")
    minStack.push(0)
    print("Action: push(-3)")
    minStack.push(-3)
    
    print(f"getMin(): {minStack.getMin()} | Expected: -3")
    
    print("Action: pop()")
    minStack.pop()
    
    print(f"top(): {minStack.top()} | Expected: 0")
    print(f"getMin(): {minStack.getMin()} | Expected: -2")

    print("\nTests completed!")
