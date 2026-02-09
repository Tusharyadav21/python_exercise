"""
Car Fleet

There are n cars at given miles away from the starting mile 0, traveling to 
a destination mile target.
You are given two integer arrays position and speed, both of length n, where position[i] 
is the position of the ith car and speed[i] is the speed of the ith car (in miles per hour).
A car can never pass another car ahead of it, but it can catch up to it and drive at 
the same speed as the car ahead. 
A car fleet is some non-empty set of cars driving at the same position and same speed. 
Note that a single car is also a car fleet.
If a car catches up to a car fleet right at the destination point, it will still be 
considered as one car fleet.
Return the number of car fleets that will arrive at the destination.

Example 1:
Input: target = 12, position = [10,8,0,5,3], speed = [2,4,1,1,3]
Output: 3
Explanation:
- The cars at 10 and 8 become a fleet, meeting each other at 12.
- The car at 0 doesn't catch up to any other car, so it is a fleet by itself.
- The cars at 5 and 3 become a fleet, meeting each other at 6.
  The fleet then moves at speed 1, and doesn't catch up to the car at 10 or 8.
- Note that no other cars meet each other before or at the destination.
"""

from typing import List

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # Implement your solution here
        pass

# Test Cases
if __name__ == "__main__":
    sol = Solution()
    
    test_cases = [
        (12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3], 3),
        (10, [3], [3], 1),
        (100, [0, 2, 4], [4, 2, 1], 1),
    ]
    
    for target, pos, spd, expected in test_cases:
        result = sol.carFleet(target, pos, spd)
        print(f"Target: {target}, Pos: {pos}, Spd: {spd} | Expected: {expected} | Result: {result}")
        # assert result == expected

    print("\nTests completed!")
