"""
╔══════════════════════════════════════════════════════════════════╗
║         CONCEPT: BIT MANIPULATION                               ║
╠══════════════════════════════════════════════════════════════════╣
║ WHEN TO USE:                                                    ║
║  - XOR for finding unique/missing elements                      ║
║  - Bit masks for subset enumeration                             ║
║  - Fast multiplication/division by powers of 2                  ║
║  - Counting set bits (Hamming weight, Hamming distance)         ║
║  - Missing number, duplicate detection                          ║
║                                                                  ║
║ CHEAT SHEET:                                                     ║
║  n & (n-1)   → clear lowest set bit                            ║
║  n & (-n)    → isolate lowest set bit                          ║
║  n ^ n = 0   → XOR self cancels                                ║
║  n ^ 0 = n   → XOR with 0 preserves                           ║
║  n << k      → multiply by 2^k                                 ║
║  n >> k      → divide by 2^k                                   ║
╚══════════════════════════════════════════════════════════════════╝
"""

# ─────────────────────────────────────────────
# PATTERN 1: XOR TRICKS
# ─────────────────────────────────────────────

def single_number(nums):
    """Find element that appears once; rest appear twice. (LC #136)
    
    XOR all numbers: pairs cancel out (a^a=0), lone element survives.
    """
    result = 0
    for n in nums:
        result ^= n
    return result


def single_number_iii(nums):
    """Two numbers appear once; rest appear twice. (LC #260)
    
    Step 1: XOR all → get x^y (the two unique numbers XORed)
    Step 2: Find a bit that differs between x and y (rightmost set bit of x^y)
    Step 3: Partition numbers into two groups by that bit → XOR each group
    """
    xor = 0
    for n in nums:
        xor ^= n                    # xor = x ^ y

    diff_bit = xor & (-xor)         # isolate rightmost differing bit

    a = 0
    for n in nums:
        if n & diff_bit:            # group 1: bit is set
            a ^= n
    b = xor ^ a                     # group 2

    return [a, b]


def missing_number(nums):
    """Find missing number in [0..n]. (LC #268)
    
    Method: XOR of (0..n) XOR all elements.
    Missing element doesn't get a pair → survives.
    """
    result = len(nums)
    for i, n in enumerate(nums):
        result ^= i ^ n
    return result


# ─────────────────────────────────────────────
# PATTERN 2: BIT COUNTING
# ─────────────────────────────────────────────

def hamming_weight(n):
    """Count number of 1 bits. (LC #191)
    
    n & (n-1) clears the LOWEST set bit each iteration.
    Count how many times until n=0.
    """
    count = 0
    while n:
        n &= n - 1                  # clear lowest set bit
        count += 1
    return count


def count_bits_dp(n):
    """Count bits of all numbers 0..n. (LC #338)
    
    dp[i] = dp[i >> 1] + (i & 1)
    Right shift removes LSB. Add 1 if current LSB is 1.
    """
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i >> 1] + (i & 1)
    return dp


def hamming_distance(x, y):
    """Bit positions where x and y differ. (LC #461)"""
    return hamming_weight(x ^ y)    # XOR isolates differing bits, count them


# ─────────────────────────────────────────────
# PATTERN 3: BIT MASK / SUBSETS ENUMERATION
# ─────────────────────────────────────────────
# n-element set → 2^n subsets → represent each as bitmask.

def enumerate_subsets(nums):
    """All subsets using bitmask. Alternative to backtracking."""
    n = len(nums)
    result = []

    for mask in range(1 << n):         # 0 to 2^n - 1
        subset = []
        for i in range(n):
            if mask & (1 << i):        # bit i is set → include nums[i]
                subset.append(nums[i])
        result.append(subset)

    return result


def can_partition_bitmask(pizza, k):
    """Can we cut pizza k ways? Bitmask DP with bitwise OR of rows. (LC #1444 variant)"""
    pass  # placeholder showing bitmask DP exists


# ─────────────────────────────────────────────
# PATTERN 4: POWER OF 2 TRICKS
# ─────────────────────────────────────────────

def is_power_of_two(n):
    """Check if n is power of 2. (LC #231)
    
    Power of 2 has exactly 1 set bit.
    n & (n-1) clears it → should be 0.
    """
    return n > 0 and (n & (n - 1)) == 0


def is_power_of_four(n):
    """Check if n is power of 4. (LC #342)
    
    Power of 4 is power of 2 with set bit at even position.
    0xAAAAAAAA = ...10101010 (bits at ODD positions)
    So power of 4: is_power_of_2 AND bit is NOT in odd positions.
    """
    return n > 0 and (n & (n-1)) == 0 and (n & 0xAAAAAAAA) == 0


def next_power_of_two(n):
    """Smallest power of 2 >= n."""
    if n <= 1:
        return 1
    n -= 1
    n |= n >> 1
    n |= n >> 2
    n |= n >> 4
    n |= n >> 8
    n |= n >> 16
    return n + 1


# ─────────────────────────────────────────────
# PATTERN 5: BIT ARITHMETIC TRICKS
# ─────────────────────────────────────────────

def reverse_bits(n):
    """Reverse bits of 32-bit unsigned integer. (LC #190)"""
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result


def get_sum_no_operator(a, b):
    """Add two integers without + or -. (LC #371)
    
    XOR gives sum without carry.
    AND << 1 gives carry shifted left.
    Repeat until no carry.
    """
    MASK = 0xFFFFFFFF               # 32-bit mask
    MAX = 0x7FFFFFFF                # max positive 32-bit

    while b & MASK:
        carry = (a & b) << 1
        a = a ^ b
        b = carry

    return a if a <= MAX else ~(a ^ MASK)


def divide_without_operators(dividend, divisor):
    """Integer division without * or /. (LC #29)"""
    if dividend == -(2**31) and divisor == -1:
        return 2**31 - 1            # overflow case

    negative = (dividend < 0) != (divisor < 0)
    a, b = abs(dividend), abs(divisor)
    result = 0

    while a >= b:
        temp, multiple = b, 1
        while a >= temp << 1:
            temp <<= 1              # double divisor
            multiple <<= 1         # double count
        a -= temp
        result += multiple

    return -result if negative else result


# ─────────────────────────────────────────────
# PATTERN 6: FIND TWO NON-REPEATING
# ─────────────────────────────────────────────

def find_duplicate_and_missing(arr):
    """Find the duplicate and missing number in [1..n]. Bit technique."""
    n = len(arr)
    xor = 0
    for i, num in enumerate(arr):
        xor ^= (i + 1) ^ num           # XOR all expected and actual

    # xor = missing ^ duplicate
    # Find rightmost set bit to separate them
    diff_bit = xor & (-xor)

    x = y = 0
    for i, num in enumerate(arr):
        if (i + 1) & diff_bit:
            x ^= (i + 1)
        else:
            y ^= (i + 1)
        if num & diff_bit:
            x ^= num
        else:
            y ^= num

    # Now determine which is duplicate and which is missing
    for num in arr:
        if num == x:
            return x, y             # x=duplicate, y=missing
    return y, x                     # y=duplicate, x=missing


# ─────────────────────────────────────────────
# TESTS
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=== BIT MANIPULATION ===")

    print(f"Single number [2,2,1]: {single_number([2,2,1])}")          # 1
    print(f"Single number [4,1,2,1,2]: {single_number([4,1,2,1,2])}")  # 4
    print(f"Two singles [1,2,1,3,2,5]: {single_number_iii([1,2,1,3,2,5])}")  # [3,5]
    print(f"Missing in [3,0,1]: {missing_number([3,0,1])}")            # 2

    print(f"Hamming weight of 11 (1011): {hamming_weight(11)}")        # 3
    print(f"Count bits 0..5: {count_bits_dp(5)}")                      # [0,1,1,2,1,2]
    print(f"Hamming distance 1,4: {hamming_distance(1, 4)}")           # 2 (01 vs 100)

    print(f"Subsets of [1,2,3] (bitmask): {enumerate_subsets([1,2,3])}")

    print(f"Is 16 power of 2? {is_power_of_two(16)}")    # True
    print(f"Is 18 power of 2? {is_power_of_two(18)}")    # False
    print(f"Is 16 power of 4? {is_power_of_four(16)}")   # True
    print(f"Is 8 power of 4? {is_power_of_four(8)}")     # False

    print(f"Reverse bits of 43261596: {reverse_bits(43261596)}")       # 964176192
    print(f"Sum without +: 1+2 = {get_sum_no_operator(1, 2)}")         # 3
    print(f"Divide 10/3 = {divide_without_operators(10, 3)}")          # 3
