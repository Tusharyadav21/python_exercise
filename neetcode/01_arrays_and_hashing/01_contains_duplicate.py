"""
Contains Duplicate

Given an integer array nums, return true if any value appears at least twice in the array, 
and return false if every element is distinct.

Example 1:
Input: nums = [1,2,3,1]
Output: true

Example 2:
Input: nums = [1,2,3,4]
Output: false

Example 3:
Input: nums = [1,1,1,3,3,4,3,2,4,2]
Output: true
"""

from typing import List

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        # Implement your solution here
        return len(nums) != len(set(nums))

# Test Cases
if __name__ == "__main__":
    sol = Solution()
    
    test_cases = [
        ([1, 2, 3, 1], True),
        ([1, 2, 3, 4], False),
        ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
        ([], False),
        ([1], False),
    ]
    
    for nums, expected in test_cases:
        result = sol.containsDuplicate(nums)
        print(f"Input: {nums} | Expected: {expected} | Result: {result}")
        # assert result == expected, f"Failed for {nums}"

    print("\nTests completed!")
