"""
╔══════════════════════════════════════════════════════════════╗
║              CONCEPT: SLIDING WINDOW                        ║
╠══════════════════════════════════════════════════════════════╣
║ WHEN TO USE:                                                ║
║  - Subarray / substring problems with a contiguous window   ║
║  - Finding max/min/sum in a range                           ║
║  - Problems asking "longest", "shortest", "exactly k"       ║
║                                                              ║
║ KEY IDEA:                                                    ║
║  Expand right pointer, shrink left pointer when condition    ║
║  is violated. Avoids O(n²) brute force → O(n).             ║
╚══════════════════════════════════════════════════════════════╝
"""

# ─────────────────────────────────────────────
# PATTERN 1: FIXED SIZE WINDOW
# ─────────────────────────────────────────────
# Template: slide a window of size k across array
#
#   [l ---- r]  →  [  l ---- r]  →  [    l ---- r]
#
def fixed_window_template(arr, k):
    """Max sum of subarray of size k."""
    window_sum = sum(arr[:k])
    max_sum = window_sum

    for r in range(k, len(arr)):
        window_sum += arr[r]       # expand right
        window_sum -= arr[r - k]   # shrink left (drop oldest)
        max_sum = max(max_sum, window_sum)

    return max_sum


# ─────────────────────────────────────────────
# PATTERN 2: VARIABLE SIZE WINDOW
# ─────────────────────────────────────────────
# Template: grow window until condition breaks, then shrink
#
#   l → → → r          (expand)
#   l ← r              (shrink when invalid)
#
def variable_window_template(s, k):
    """Longest substring with at most k distinct characters."""
    from collections import defaultdict
    freq = defaultdict(int)
    l = 0
    longest = 0

    for r in range(len(s)):
        freq[s[r]] += 1                         # add right char

        while len(freq) > k:                    # window invalid
            freq[s[l]] -= 1
            if freq[s[l]] == 0:
                del freq[s[l]]
            l += 1                              # shrink left

        longest = max(longest, r - l + 1)      # valid window size

    return longest


# ─────────────────────────────────────────────
# PATTERN 3: EXACT CONDITION (at most k trick)
# ─────────────────────────────────────────────
# "Exactly k" = "at most k" - "at most k-1"
# Used when window shrinking alone doesn't isolate exact count.

def subarrays_with_exactly_k(arr, k):
    """Count subarrays with exactly k odd numbers."""
    def at_most(arr, k):
        l, count, res = 0, 0, 0
        for r in range(len(arr)):
            count += arr[r] % 2         # add 1 if odd
            while count > k:
                count -= arr[l] % 2
                l += 1
            res += r - l + 1            # all windows ending at r
        return res

    return at_most(arr, k) - at_most(arr, k - 1)


# ─────────────────────────────────────────────
# CLASSIC PROBLEMS USING THIS PATTERN
# ─────────────────────────────────────────────

def longest_substring_no_repeat(s):
    """Longest substring without repeating characters. (LC #3)"""
    seen = {}
    l = 0
    longest = 0

    for r, ch in enumerate(s):
        if ch in seen and seen[ch] >= l:
            l = seen[ch] + 1            # jump left past duplicate
        seen[ch] = r
        longest = max(longest, r - l + 1)

    return longest


def min_window_substring(s, t):
    """Minimum window in s containing all chars of t. (LC #76)"""
    from collections import Counter
    need = Counter(t)
    have = {}
    formed = 0
    required = len(need)
    l = 0
    res = ""
    res_len = float("inf")

    for r, ch in enumerate(s):
        have[ch] = have.get(ch, 0) + 1
        if ch in need and have[ch] == need[ch]:
            formed += 1

        while formed == required:
            if r - l + 1 < res_len:
                res_len = r - l + 1
                res = s[l:r+1]
            have[s[l]] -= 1
            if s[l] in need and have[s[l]] < need[s[l]]:
                formed -= 1
            l += 1

    return res


def max_consecutive_ones_with_k_flips(nums, k):
    """Longest subarray of 1s after flipping at most k zeros. (LC #1004)"""
    l = 0
    zeros = 0
    longest = 0

    for r in range(len(nums)):
        if nums[r] == 0:
            zeros += 1
        while zeros > k:
            if nums[l] == 0:
                zeros -= 1
            l += 1
        longest = max(longest, r - l + 1)

    return longest


# ─────────────────────────────────────────────
# TESTS
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=== SLIDING WINDOW ===")

    # Fixed window
    arr = [2, 1, 5, 1, 3, 2]
    print(f"Max sum window k=3: {fixed_window_template(arr, 3)}")  # 9

    # Variable window
    s = "araaci"
    print(f"Longest k=2 distinct: {variable_window_template(s, 2)}")  # 4

    # Exact count
    arr2 = [1, 1, 2, 1, 1]
    print(f"Subarrays with exactly 3 odds: {subarrays_with_exactly_k(arr2, 3)}")  # 2

    # No repeat
    print(f"Longest no-repeat in 'abcabcbb': {longest_substring_no_repeat('abcabcbb')}")  # 3

    # Min window
    print(f"Min window 'ADOBECODEBANC' t='ABC': {min_window_substring('ADOBECODEBANC', 'ABC')}")  # BANC

    # K flips
    print(f"Max ones with 2 flips [1,1,0,0,1,1,1,0,1]: {max_consecutive_ones_with_k_flips([1,1,0,0,1,1,1,0,1], 2)}")  # 7
