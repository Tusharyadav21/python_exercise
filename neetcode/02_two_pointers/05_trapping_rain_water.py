"""
Trapping Rain Water

Given n non-negative integers representing an elevation map where the width of each bar is 1, 
compute how much water it can trap after raining.

Example 1:
Input: height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6

Example 2:
Input: height = [4,2,0,3,2,5]
Output: 9
"""

from typing import List

class Solution:
    def trap(self, height: List[int]) -> int:
        # Implement your solution here
        pass

# Test Cases
if __name__ == "__main__":
    sol = Solution()
    
    test_cases = [
        ([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),
        ([4, 2, 0, 3, 2, 5], 9),
        ([], 0),
        ([1, 2], 0),
        ([2, 0, 2], 2),
    ]
    
    for height, expected in test_cases:
        result = sol.trap(height)
        print(f"Input: {height} | Expected: {expected} | Result: {result}")
        # assert result == expected

    print("\nTests completed!")
