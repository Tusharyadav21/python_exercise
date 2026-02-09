"""
Encode and Decode Strings

Design an algorithm to encode a list of strings to a string. 
The encoded string is then sent over the network and is decoded back to the original list of strings.

Example 1:
Input: ["lint","code","love","you"]
Output: ["lint","code","love","you"]

Example 2:
Input: ["we", "say", ":", "yes"]
Output: ["we", "say", ":", "yes"]
"""

from typing import List

class Codec:
    def encode(self, strs: List[str]) -> str:
        """Encodes a list of strings to a single string."""
        # Implement your solution here
        pass

    def decode(self, s: str) -> List[str]:
        """Decodes a single string to a list of strings."""
        # Implement your solution here
        pass

# Test Cases
if __name__ == "__main__":
    codec = Codec()
    
    test_cases = [
        ["lint","code","love","you"],
        ["we", "say", ":", "yes"],
        [""],
        [],
    ]
    
    for strs in test_cases:
        encoded = codec.encode(strs)
        decoded = codec.decode(encoded)
        print(f"Input: {strs} | Encoded: '{encoded}' | Decoded: {decoded}")
        # assert decoded == strs

    print("\nTests completed!")
