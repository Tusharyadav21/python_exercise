"""
Longest Repeating Character Replacement

You are given a string s and an integer k. You can choose any character of the string 
and change it to any other uppercase English character. You can perform this operation at most k times.
Return the length of the longest substring containing the same letter you can get after 
performing the above operations.

Example 1:
Input: s = "ABAB", k = 2
Output: 4
Explanation: Replace the two 'A's with two 'B's or vice versa.

Example 2:
Input: s = "AABABBA", k = 1
Output: 4
Explanation: Replace the one 'A' in the middle with 'B' and form "AABBBBA".
The substring "BBBB" has the longest repeating character, which is 4.
"""

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # Implement your solution here
        pass

# Test Cases
if __name__ == "__main__":
    sol = Solution()
    
    test_cases = [
        ("ABAB", 2, 4),
        ("AABABBA", 1, 4),
        ("ABCDE", 1, 2),
        ("AAAA", 2, 4),
    ]
    
    for s, k, expected in test_cases:
        result = sol.characterReplacement(s, k)
        print(f"Input: s='{s}', k={k} | Expected: {expected} | Result: {result}")
        # assert result == expected

    print("\nTests completed!")
