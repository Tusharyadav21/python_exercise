"""
Search a 2D Matrix

You are given an m x n integer matrix matrix with the following two properties:
1. Each row is sorted in non-decreasing order.
2. The first integer of each row is greater than the last integer of the previous row.
Given an integer target, return true if target is in matrix or false otherwise.
You must write a solution in O(log(m * n)) time complexity.

Example 1:
Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3
Output: true

Example 2:
Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13
Output: false
"""

from typing import List

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Implement your solution here
        pass

# Test Cases
if __name__ == "__main__":
    sol = Solution()
    
    matrix1 = [[1,3,5,7],[10,11,16,20],[23,30,34,60]]
    
    test_cases = [
        (matrix1, 3, True),
        (matrix1, 13, False),
        ([[1]], 1, True),
        ([[1]], 0, False),
    ]
    
    for matrix, target, expected in test_cases:
        result = sol.searchMatrix(matrix, target)
        print(f"Matrix: {matrix}, target={target} | Expected: {expected} | Result: {result}")
        # assert result == expected

    print("\nTests completed!")
