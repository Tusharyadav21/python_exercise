"""
╔══════════════════════════════════════════════════════════════════╗
║         CONCEPT: PREFIX SUM                                     ║
╠══════════════════════════════════════════════════════════════════╣
║ WHEN TO USE:                                                    ║
║  - Range sum queries on static array                            ║
║  - Subarray sum equals k                                        ║
║  - Count subarrays with specific sum/property                   ║
║  - 2D range sum queries                                         ║
║                                                                  ║
║ KEY IDEA:                                                        ║
║  Precompute prefix[i] = sum of arr[0..i-1].                    ║
║  sum(l, r) = prefix[r+1] - prefix[l]  → O(1) per query!       ║
║                                                                  ║
║ HASHMAP TRICK:                                                   ║
║  "Count subarrays with sum k" →                                ║
║  Track seen prefix sums. If prefix[j] - k was seen at i,       ║
║  then subarray [i+1..j] sums to k.                             ║
╚══════════════════════════════════════════════════════════════════╝
"""

# ─────────────────────────────────────────────
# PATTERN 1: BASIC PREFIX SUM
# ─────────────────────────────────────────────

class PrefixSum:
    """O(n) build, O(1) range sum query."""

    def __init__(self, nums):
        self.prefix = [0] * (len(nums) + 1)
        for i, n in enumerate(nums):
            self.prefix[i + 1] = self.prefix[i] + n

    def range_sum(self, l, r):
        """Sum of nums[l..r] inclusive (0-indexed)."""
        return self.prefix[r + 1] - self.prefix[l]


# ─────────────────────────────────────────────
# PATTERN 2: SUBARRAY SUM EQUALS K (HashMap)
# ─────────────────────────────────────────────
# prefix[j] - prefix[i] = k
# → prefix[i] = prefix[j] - k
# If we've seen prefix[j]-k before, a valid subarray exists.

def subarray_sum_equals_k(nums, k):
    """Count subarrays that sum to k. (LC #560)"""
    from collections import defaultdict

    prefix_count = defaultdict(int)
    prefix_count[0] = 1             # empty prefix (sum=0 seen once)

    prefix = 0
    count = 0

    for num in nums:
        prefix += num
        count += prefix_count[prefix - k]  # how many times we've seen prefix-k
        prefix_count[prefix] += 1

    return count


def longest_subarray_sum_k(nums, k):
    """Longest subarray summing to k."""
    prefix_index = {0: -1}          # prefix_sum → earliest index seen
    prefix = 0
    longest = 0

    for i, num in enumerate(nums):
        prefix += num
        if prefix - k in prefix_index:
            longest = max(longest, i - prefix_index[prefix - k])
        if prefix not in prefix_index:
            prefix_index[prefix] = i    # only store first occurrence

    return longest


# ─────────────────────────────────────────────
# PATTERN 3: SUBARRAY DIVISIBLE BY K
# ─────────────────────────────────────────────
# prefix[j] - prefix[i] divisible by k
# → (prefix[j] - prefix[i]) % k == 0
# → prefix[j] % k == prefix[i] % k
# Store counts of remainders!

def subarrays_divisible_by_k(nums, k):
    """Count subarrays divisible by k. (LC #974)"""
    from collections import defaultdict

    remainder_count = defaultdict(int)
    remainder_count[0] = 1
    prefix = 0
    count = 0

    for num in nums:
        prefix += num
        remainder = prefix % k
        if remainder < 0:               # Python handles negative mod, but be safe
            remainder += k
        count += remainder_count[remainder]
        remainder_count[remainder] += 1

    return count


# ─────────────────────────────────────────────
# PATTERN 4: PRODUCT PREFIX / SUFFIX ARRAY
# ─────────────────────────────────────────────
# For each position, answer = prefix_product[i] * suffix_product[i]

def product_except_self(nums):
    """Product of all elements except self, no division. (LC #238)"""
    n = len(nums)
    result = [1] * n

    # Left pass: result[i] = product of everything to the LEFT
    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]

    # Right pass: multiply by product of everything to the RIGHT
    suffix = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]

    return result


# ─────────────────────────────────────────────
# PATTERN 5: 2D PREFIX SUM
# ─────────────────────────────────────────────
# prefix[i][j] = sum of rectangle from (0,0) to (i-1,j-1)
# query(r1,c1,r2,c2) = prefix[r2+1][c2+1] - prefix[r1][c2+1]
#                    - prefix[r2+1][c1] + prefix[r1][c1]
# (Inclusion-Exclusion principle)

class NumMatrix:
    """2D range sum query. (LC #304)"""

    def __init__(self, matrix):
        rows, cols = len(matrix), len(matrix[0])
        self.prefix = [[0] * (cols + 1) for _ in range(rows + 1)]

        for r in range(rows):
            for c in range(cols):
                self.prefix[r+1][c+1] = (
                    matrix[r][c]
                    + self.prefix[r][c+1]    # top
                    + self.prefix[r+1][c]    # left
                    - self.prefix[r][c]      # subtract double-counted top-left corner
                )

    def sum_region(self, r1, c1, r2, c2):
        return (
            self.prefix[r2+1][c2+1]
            - self.prefix[r1][c2+1]
            - self.prefix[r2+1][c1]
            + self.prefix[r1][c1]
        )


# ─────────────────────────────────────────────
# PATTERN 6: BALANCE POINT / PIVOT INDEX
# ─────────────────────────────────────────────
# At pivot: left_sum == right_sum
# right_sum = total - left_sum - nums[i]

def pivot_index(nums):
    """Find pivot where left sum equals right sum. (LC #724)"""
    total = sum(nums)
    left_sum = 0

    for i, num in enumerate(nums):
        right_sum = total - left_sum - num
        if left_sum == right_sum:
            return i
        left_sum += num

    return -1


# ─────────────────────────────────────────────
# TESTS
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=== PREFIX SUM ===")

    ps = PrefixSum([1, 2, 3, 4, 5])
    print(f"Range sum [1..3] (should be 9): {ps.range_sum(1, 3)}")   # 2+3+4=9
    print(f"Range sum [0..4] (should be 15): {ps.range_sum(0, 4)}")  # 15

    print(f"Subarrays summing to 2 in [1,1,1]: {subarray_sum_equals_k([1,1,1], 2)}")  # 2
    print(f"Subarrays summing to 3 in [1,2,1,2,1]: {subarray_sum_equals_k([1,2,1,2,1], 3)}")  # 4

    print(f"Longest subarray sum=3 in [1,1,1,1,1]: {longest_subarray_sum_k([1,1,1,1,1], 3)}")  # 3

    print(f"Subarrays divisible by 5 in [4,5,0,-2,-3,1]: {subarrays_divisible_by_k([4,5,0,-2,-3,1], 5)}")  # 7

    print(f"Product except self [1,2,3,4]: {product_except_self([1,2,3,4])}")  # [24,12,8,6]

    matrix = [
        [3, 0, 1, 4, 2],
        [5, 6, 3, 2, 1],
        [1, 2, 0, 1, 5],
        [4, 1, 0, 1, 7],
        [1, 0, 3, 0, 5]
    ]
    nm = NumMatrix(matrix)
    print(f"2D sum (2,1)-(4,3) (should be 8): {nm.sum_region(2, 1, 4, 3)}")  # 8

    print(f"Pivot index [1,7,3,6,5,6] (should be 3): {pivot_index([1,7,3,6,5,6])}")  # 3
    print(f"Pivot index [1,2,3] (should be -1): {pivot_index([1,2,3])}")  # -1
