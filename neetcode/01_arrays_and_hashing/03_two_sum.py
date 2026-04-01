"""
Two Sum

Given an array of integers nums and an integer target, return indices of the two numbers
such that they add up to target.
You may assume that each input would have exactly one solution, and you may not use
the same element twice.
You can return the answer in any order.

Example 1:
Input: nums = [2,7,11,15], target = 9
Output: [0,1]

Example 2:
Input: nums = [3,2,4], target = 6
Output: [1,2]
"""

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(0, len(nums)):
            for j in range(i, len(nums)):
                if nums[i] + nums[j] == target and i != j:
                    return [i, j]
        return []


# Test Cases
if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),
    ]

    for nums, target, expected in test_cases:
        result = sol.twoSum(nums, target)
        # Sort results for comparison since order doesn't matter
        sorted_result = sorted(result) if result else None
        sorted_expected = sorted(expected)
        print(
            f"Input: {nums}, target={target} | Expected: {expected} | Result: {result}"
        )
        # assert sorted_result == sorted_expected

    print("\nTests completed!")
