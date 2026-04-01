"""
╔══════════════════════════════════════════════════════════════╗
║              CONCEPT: TWO POINTERS                          ║
╠══════════════════════════════════════════════════════════════╣
║ WHEN TO USE:                                                ║
║  - Sorted array problems (pair sum, triplets)               ║
║  - Palindrome / symmetry checks                             ║
║  - Merging two sorted arrays                                ║
║  - Partitioning (Dutch flag, remove duplicates)             ║
║                                                              ║
║ KEY IDEA:                                                    ║
║  Place pointers at opposite ends (or both at start) and     ║
║  move them toward each other based on comparison.           ║
║  Eliminates need for nested loops → O(n) from O(n²).       ║
╚══════════════════════════════════════════════════════════════╝
"""

# ─────────────────────────────────────────────
# PATTERN 1: OPPOSITE ENDS → MOVE INWARD
# ─────────────────────────────────────────────
# l → → ← ← r  (squeeze inward based on condition)

def two_sum_sorted(arr, target):
    """Find pair that sums to target in sorted array. (LC #167)"""
    l, r = 0, len(arr) - 1

    while l < r:
        s = arr[l] + arr[r]
        if s == target:
            return [l + 1, r + 1]      # 1-indexed
        elif s < target:
            l += 1                      # need bigger sum
        else:
            r -= 1                      # need smaller sum

    return []


def is_palindrome(s):
    """Check if string is palindrome ignoring non-alphanumeric. (LC #125)"""
    l, r = 0, len(s) - 1

    while l < r:
        while l < r and not s[l].isalnum():
            l += 1
        while l < r and not s[r].isalnum():
            r -= 1
        if s[l].lower() != s[r].lower():
            return False
        l += 1
        r -= 1

    return True


def container_with_most_water(heights):
    """Max water between two bars. (LC #11)
    
    WHY move the shorter bar?
    Moving the taller bar can only decrease width AND height → always worse.
    Moving the shorter bar MIGHT find a taller one → potentially better.
    """
    l, r = 0, len(heights) - 1
    max_water = 0

    while l < r:
        width = r - l
        water = width * min(heights[l], heights[r])
        max_water = max(max_water, water)

        if heights[l] < heights[r]:
            l += 1
        else:
            r -= 1

    return max_water


# ─────────────────────────────────────────────
# PATTERN 2: BOTH POINTERS FROM START (FAST/SLOW)
# ─────────────────────────────────────────────
# slow →    (valid zone boundary)
# fast → → (scanner)

def remove_duplicates_sorted(nums):
    """Remove duplicates in-place from sorted array. (LC #26)"""
    slow = 0

    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:   # new unique element
            slow += 1
            nums[slow] = nums[fast]    # place after valid zone

    return slow + 1                    # length of unique part


def move_zeros(nums):
    """Move all zeros to end while preserving order. (LC #283)"""
    slow = 0                           # insertion pointer for non-zeros

    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1

    return nums


# ─────────────────────────────────────────────
# PATTERN 3: THREE POINTERS (3SUM style)
# ─────────────────────────────────────────────
# Fix one element, use two-pointer on the rest.

def three_sum(nums):
    """All unique triplets summing to zero. (LC #15)"""
    nums.sort()
    result = []

    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue                    # skip duplicate anchors

        l, r = i + 1, len(nums) - 1

        while l < r:
            s = nums[i] + nums[l] + nums[r]
            if s == 0:
                result.append([nums[i], nums[l], nums[r]])
                while l < r and nums[l] == nums[l + 1]:
                    l += 1             # skip duplicate lefts
                while l < r and nums[r] == nums[r - 1]:
                    r -= 1             # skip duplicate rights
                l += 1
                r -= 1
            elif s < 0:
                l += 1
            else:
                r -= 1

    return result


# ─────────────────────────────────────────────
# PATTERN 4: DUTCH NATIONAL FLAG (3-WAY PARTITION)
# ─────────────────────────────────────────────
# [0s | 1s | unknowns | 2s]
#  ↑low  ↑mid              ↑high

def sort_colors(nums):
    """Sort array of 0,1,2 in one pass. (LC #75)"""
    low, mid, high = 0, 0, len(nums) - 1

    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1               # don't increment mid — need to inspect swapped value

    return nums


# ─────────────────────────────────────────────
# TESTS
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=== TWO POINTERS ===")

    print(f"Two sum sorted [2,7,11,15] target=9: {two_sum_sorted([2,7,11,15], 9)}")  # [1,2]
    print(f"Is palindrome 'A man a plan a canal Panama': {is_palindrome('A man a plan a canal Panama')}")  # True
    print(f"Container most water [1,8,6,2,5,4,8,3,7]: {container_with_most_water([1,8,6,2,5,4,8,3,7])}")  # 49

    nums = [1, 1, 2, 2, 3]
    print(f"Remove duplicates, new len: {remove_duplicates_sorted(nums)}")  # 3

    print(f"Move zeros [0,1,0,3,12]: {move_zeros([0,1,0,3,12])}")  # [1,3,12,0,0]
    print(f"3Sum [-1,0,1,2,-1,-4]: {three_sum([-1,0,1,2,-1,-4])}")  # [[-1,-1,2],[-1,0,1]]
    print(f"Sort colors [2,0,2,1,1,0]: {sort_colors([2,0,2,1,1,0])}")  # [0,0,1,1,2,2]
