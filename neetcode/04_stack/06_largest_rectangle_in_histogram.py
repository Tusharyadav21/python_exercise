"""
Largest Rectangle In Histogram

Given an array of integers heights representing the histogram's bar height where 
the width of each bar is 1, return the area of the largest rectangle in the histogram.

Example 1:
Input: heights = [2,1,5,6,2,3]
Output: 10
Explanation: The above is a histogram where width of each bar is 1.
The largest rectangle is shown in the red area, which has an area = 10 units.

Example 2:
Input: heights = [2,4]
Output: 4
"""

from typing import List

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # Implement your solution here
        pass

# Test Cases
if __name__ == "__main__":
    sol = Solution()
    
    test_cases = [
        ([2, 1, 5, 6, 2, 3], 10),
        ([2, 4], 4),
        ([1, 1], 2),
        ([2, 1, 2], 3),
    ]
    
    for heights, expected in test_cases:
        result = sol.largestRectangleArea(heights)
        print(f"Input: {heights} | Expected: {expected} | Result: {result}")
        # assert result == expected

    print("\nTests completed!")
