"""
Valid Anagram

Given two strings s and t, return true if t is an anagram of s, and false otherwise.
An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, 
typically using all the original letters exactly once.

Example 1:
Input: s = "anagram", t = "nagaram"
Output: true

Example 2:
Input: s = "rat", t = "car"
Output: false
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Implement your solution here
        pass

# Test Cases
if __name__ == "__main__":
    sol = Solution()
    
    test_cases = [
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("a", "a", True),
        ("ab", "a", False),
    ]
    
    for s, t, expected in test_cases:
        result = sol.isAnagram(s, t)
        print(f"Input: s='{s}', t='{t}' | Expected: {expected} | Result: {result}")
        # assert result == expected

    print("\nTests completed!")
