"""
Top K Frequent Elements

Given an integer array nums and an integer k, return the k most frequent elements. 
You may return the answer in any order.

Example 1:
Input: nums = [1,1,1,2,2,3], k = 2
Output: [1,2]

Example 2:
Input: nums = [1], k = 1
Output: [1]
"""

from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Implement your solution here
        pass

# Test Cases
if __name__ == "__main__":
    sol = Solution()
    
    test_cases = [
        ([1, 1, 1, 2, 2, 3], 2, [1, 2]),
        ([1], 1, [1]),
        ([1, 2], 2, [1, 2]),
    ]
    
    for nums, k, expected in test_cases:
        result = sol.topKFrequent(nums, k)
        print(f"Input: {nums}, k={k} | Expected: {expected} | Result: {result}")
        # if result:
        #     assert sorted(result) == sorted(expected)

    print("\nTests completed!")
