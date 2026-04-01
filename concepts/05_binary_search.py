"""
╔══════════════════════════════════════════════════════════════════╗
║         CONCEPT: BINARY SEARCH                                  ║
╠══════════════════════════════════════════════════════════════════╣
║ WHEN TO USE:                                                    ║
║  - Sorted array with O(log n) search requirement               ║
║  - Finding boundary / first-true / last-true in monotonic cond ║
║  - Search on answer space (not array itself)                    ║
║  - Rotated sorted array problems                                ║
║                                                                  ║
║ KEY IDEA:                                                        ║
║  Eliminate HALF the search space each step.                     ║
║  Always ask: "Can I eliminate left half or right half?"         ║
║  mid = l + (r - l) // 2  (avoids integer overflow)             ║
╚══════════════════════════════════════════════════════════════════╝
"""

# ─────────────────────────────────────────────
# PATTERN 1: CLASSIC BINARY SEARCH
# ─────────────────────────────────────────────
def binary_search(nums, target):
    """Find index of target in sorted array. (LC #704)"""
    l, r = 0, len(nums) - 1

    while l <= r:
        mid = l + (r - l) // 2

        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            l = mid + 1             # target in right half
        else:
            r = mid - 1             # target in left half

    return -1


# ─────────────────────────────────────────────
# PATTERN 2: FIND FIRST / LAST OCCURRENCE
# ─────────────────────────────────────────────
# Key: don't return immediately, keep reducing range.

def find_first_occurrence(nums, target):
    """First position of target in sorted array with duplicates."""
    l, r = 0, len(nums) - 1
    result = -1

    while l <= r:
        mid = l + (r - l) // 2
        if nums[mid] == target:
            result = mid            # record, but keep searching LEFT
            r = mid - 1
        elif nums[mid] < target:
            l = mid + 1
        else:
            r = mid - 1

    return result


def find_last_occurrence(nums, target):
    """Last position of target."""
    l, r = 0, len(nums) - 1
    result = -1

    while l <= r:
        mid = l + (r - l) // 2
        if nums[mid] == target:
            result = mid            # record, but keep searching RIGHT
            l = mid + 1
        elif nums[mid] < target:
            l = mid + 1
        else:
            r = mid - 1

    return result


# ─────────────────────────────────────────────
# PATTERN 3: FIND BOUNDARY (first True in F..F..T..T)
# ─────────────────────────────────────────────
# UNIVERSAL TEMPLATE for monotonic condition problems.
# Condition: False, False, ..., True, True, True
# Find leftmost True.

def find_boundary(nums):
    """Find first True in a boolean array F..F..T..T."""
    l, r = 0, len(nums) - 1
    result = -1

    while l <= r:
        mid = l + (r - l) // 2
        if nums[mid]:               # True → might be answer, go left
            result = mid
            r = mid - 1
        else:                       # False → go right
            l = mid + 1

    return result


def first_bad_version(n, is_bad_fn):
    """Find first bad version in 1..n. (LC #278)
    F F F T T T → find first T
    """
    l, r = 1, n
    result = n

    while l <= r:
        mid = l + (r - l) // 2
        if is_bad_fn(mid):
            result = mid
            r = mid - 1
        else:
            l = mid + 1

    return result


def search_insert_position(nums, target):
    """Find index if target exists, else insertion position. (LC #35)"""
    l, r = 0, len(nums) - 1
    result = len(nums)              # default: insert at end

    while l <= r:
        mid = l + (r - l) // 2
        if nums[mid] >= target:
            result = mid
            r = mid - 1
        else:
            l = mid + 1

    return result


# ─────────────────────────────────────────────
# PATTERN 4: SEARCH ON ANSWER SPACE
# ─────────────────────────────────────────────
# Don't search array; search the RANGE of possible answers.
# "Is X a valid answer?" → binary search on X.

def min_days_to_make_bouquets(bloom_day, m, k):
    """Minimum days to make m bouquets of k adjacent flowers. (LC #1482)
    
    Key insight: if D days is valid, D+1 is also valid → monotonic!
    Binary search on D (days) from min to max bloom_day.
    """
    def can_make(days):
        bouquets = flowers = 0
        for bd in bloom_day:
            if bd <= days:
                flowers += 1
                if flowers == k:
                    bouquets += 1
                    flowers = 0
            else:
                flowers = 0
        return bouquets >= m

    if len(bloom_day) < m * k:
        return -1

    l, r = min(bloom_day), max(bloom_day)
    result = r

    while l <= r:
        mid = l + (r - l) // 2
        if can_make(mid):
            result = mid
            r = mid - 1
        else:
            l = mid + 1

    return result


def koko_eating_bananas(piles, h):
    """Min eating speed to finish all piles in h hours. (LC #875)"""
    import math

    def can_finish(speed):
        return sum(math.ceil(p / speed) for p in piles) <= h

    l, r = 1, max(piles)
    result = r

    while l <= r:
        mid = l + (r - l) // 2
        if can_finish(mid):
            result = mid
            r = mid - 1
        else:
            l = mid + 1

    return result


# ─────────────────────────────────────────────
# PATTERN 5: ROTATED SORTED ARRAY
# ─────────────────────────────────────────────
# KEY: One half is always sorted. Use that to decide direction.

def search_rotated(nums, target):
    """Search in rotated sorted array. (LC #33)"""
    l, r = 0, len(nums) - 1

    while l <= r:
        mid = l + (r - l) // 2

        if nums[mid] == target:
            return mid

        # Left half is sorted
        if nums[l] <= nums[mid]:
            if nums[l] <= target < nums[mid]:
                r = mid - 1
            else:
                l = mid + 1
        # Right half is sorted
        else:
            if nums[mid] < target <= nums[r]:
                l = mid + 1
            else:
                r = mid - 1

    return -1


def find_minimum_rotated(nums):
    """Find minimum in rotated sorted array. (LC #153)
    
    KEY: minimum is always in the unsorted half.
    If nums[mid] > nums[r] → min is in right half.
    Else → min is in left half (including mid).
    """
    l, r = 0, len(nums) - 1

    while l < r:
        mid = l + (r - l) // 2
        if nums[mid] > nums[r]:
            l = mid + 1             # right half has minimum
        else:
            r = mid                 # left half (include mid)

    return nums[l]


# ─────────────────────────────────────────────
# TESTS
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=== BINARY SEARCH ===")

    arr = [-1, 0, 3, 5, 9, 12]
    print(f"Search 9 in {arr}: {binary_search(arr, 9)}")           # 4
    print(f"Search 2 in {arr}: {binary_search(arr, 2)}")           # -1

    dupes = [1, 2, 2, 2, 3, 4]
    print(f"First 2 in {dupes}: {find_first_occurrence(dupes, 2)}") # 1
    print(f"Last 2 in {dupes}: {find_last_occurrence(dupes, 2)}")   # 3

    bools = [False, False, True, True, True]
    print(f"First True boundary: {find_boundary(bools)}")           # 2

    print(f"Insert pos 5 in [-1,0,3,5,9,12]: {search_insert_position([-1,0,3,5,9,12], 5)}")  # 3
    print(f"Insert pos 2 in [-1,0,3,5,9,12]: {search_insert_position([-1,0,3,5,9,12], 2)}")  # 2

    print(f"Min bouquet days [1,10,3,10,2] m=3 k=1: {min_days_to_make_bouquets([1,10,3,10,2], 3, 1)}")  # 3
    print(f"Koko [3,6,7,11] h=8: {koko_eating_bananas([3,6,7,11], 8)}")  # 4

    rotated = [4, 5, 6, 7, 0, 1, 2]
    print(f"Search 0 in {rotated}: {search_rotated(rotated, 0)}")   # 4
    print(f"Min of {rotated}: {find_minimum_rotated(rotated)}")     # 0
