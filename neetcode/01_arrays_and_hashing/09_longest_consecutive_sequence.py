"""
Longest Consecutive Sequence

Given an unsorted array of integers nums, return the length of the longest consecutive 
elements sequence.
You must write an algorithm that runs in O(n) time.

Example 1:
Input: nums = [100,4,200,1,3,2]
Output: 4
Explanation: The longest consecutive elements sequence is [1, 2, 3, 4]. Therefore its length is 4.

Example 2:
Input: nums = [0,3,7,2,5,8,4,6,0,1]
Output: 9
"""

from typing import List

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Implement your solution here
        pass

# Test Cases
if __name__ == "__main__":
    sol = Solution()
    
    test_cases = [
        ([100, 4, 200, 1, 3, 2], 4),
        ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
        ([], 0),
        ([1], 1),
    ]
    
    for nums, expected in test_cases:
        result = sol.longestConsecutive(nums)
        print(f"Input: {nums} | Expected: {expected} | Result: {result}")
        # assert result == expected

    print("\nTests completed!")
