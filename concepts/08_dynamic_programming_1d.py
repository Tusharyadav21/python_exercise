"""
╔══════════════════════════════════════════════════════════════════╗
║         CONCEPT: DYNAMIC PROGRAMMING (1D)                       ║
╠══════════════════════════════════════════════════════════════════╣
║ WHEN TO USE:                                                    ║
║  - "How many ways", "max/min cost", "is it possible"            ║
║  - Problem has optimal substructure + overlapping subproblems   ║
║  - Can define dp[i] as answer for subproblem of size i          ║
║                                                                  ║
║ KEY IDEA:                                                        ║
║  Break problem into smaller subproblems.                        ║
║  dp[i] = answer using first i elements (or up to position i).  ║
║  Build bottom-up OR memoize top-down.                           ║
║                                                                  ║
║ 3-STEP RECIPE:                                                   ║
║  1. Define: what does dp[i] mean?                               ║
║  2. Recurrence: dp[i] = f(dp[i-1], dp[i-2], ...)              ║
║  3. Base case: dp[0], dp[1]                                     ║
╚══════════════════════════════════════════════════════════════════╝
"""

# ─────────────────────────────────────────────
# PATTERN 1: LINEAR DP (Fibonacci-style)
# ─────────────────────────────────────────────
# dp[i] depends on a fixed number of previous states.

def climbing_stairs(n):
    """Ways to climb n stairs (1 or 2 steps). (LC #70)
    
    dp[i] = ways to reach step i
    dp[i] = dp[i-1] + dp[i-2]  (came from i-1 or i-2)
    Base: dp[0]=1, dp[1]=1
    """
    if n <= 2:
        return n
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b


def house_robber(nums):
    """Max amount from non-adjacent houses. (LC #198)
    
    dp[i] = max money considering first i houses
    dp[i] = max(dp[i-1],        # skip house i
                dp[i-2] + nums[i])  # rob house i
    """
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]

    prev2, prev1 = 0, nums[0]
    for i in range(1, len(nums)):
        curr = max(prev1, prev2 + nums[i])
        prev2, prev1 = prev1, curr

    return prev1


def house_robber_circular(nums):
    """House robber on circular street — first and last are adjacent. (LC #213)"""
    def rob_linear(arr):
        prev2 = prev1 = 0
        for n in arr:
            prev2, prev1 = prev1, max(prev1, prev2 + n)
        return prev1

    return max(nums[0], rob_linear(nums[1:]), rob_linear(nums[:-1]))


# ─────────────────────────────────────────────
# PATTERN 2: DECISION DP (Include/Skip)
# ─────────────────────────────────────────────

def coin_change(coins, amount):
    """Min coins to make amount. (LC #322)
    
    dp[i] = min coins to make amount i
    dp[i] = min(dp[i - coin] + 1) for each coin ≤ i
    Base: dp[0] = 0
    """
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)

    return dp[amount] if dp[amount] != float('inf') else -1


def coin_change_ways(coins, amount):
    """Count ways to make amount (order doesn't matter). (LC #518)
    
    KEY DIFFERENCE from coin_change:
    - Here: dp[i] = count of combinations
    - Outer loop: coins (ensures we count unordered combos)
    - Inner loop: amounts
    """
    dp = [0] * (amount + 1)
    dp[0] = 1                   # 1 way to make 0: use nothing

    for coin in coins:          # outer loop = coins (not amounts!)
        for i in range(coin, amount + 1):
            dp[i] += dp[i - coin]

    return dp[amount]


# ─────────────────────────────────────────────
# PATTERN 3: SUBSEQUENCE DP
# ─────────────────────────────────────────────

def longest_increasing_subsequence(nums):
    """Length of LIS. (LC #300)
    
    dp[i] = length of LIS ending at index i
    dp[i] = max(dp[j] + 1) for all j < i where nums[j] < nums[i]
    O(n²) approach. O(n log n) with patience sort.
    """
    dp = [1] * len(nums)

    for i in range(1, len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)


def lis_binary_search(nums):
    """LIS in O(n log n) using patience sorting (tails array)."""
    import bisect
    tails = []

    for num in nums:
        pos = bisect.bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)   # extend
        else:
            tails[pos] = num    # replace

    return len(tails)


def word_break(s, word_dict):
    """Can s be segmented into words from wordDict. (LC #139)
    
    dp[i] = True if s[:i] can be segmented
    dp[i] = any(dp[j] and s[j:i] in wordDict) for j < i
    """
    word_set = set(word_dict)
    dp = [False] * (len(s) + 1)
    dp[0] = True                        # empty string is segmentable

    for i in range(1, len(s) + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break

    return dp[len(s)]


# ─────────────────────────────────────────────
# PATTERN 4: PARTITION DP (split into parts)
# ─────────────────────────────────────────────

def partition_equal_subset_sum(nums):
    """Can array be split into 2 equal-sum subsets? (LC #416)
    
    Key: target = total / 2. Find subset summing to target.
    dp[s] = True if sum s is achievable from some subset.
    """
    total = sum(nums)
    if total % 2 != 0:
        return False

    target = total // 2
    dp = {0}                    # achievable sums so far

    for num in nums:
        dp = {s + num for s in dp} | dp    # add num or skip

    return target in dp


# ─────────────────────────────────────────────
# PATTERN 5: PALINDROME DP
# ─────────────────────────────────────────────

def longest_palindromic_subsequence(s):
    """Length of longest palindromic subsequence. (LC #516)
    
    dp[l][r] = LPS of s[l..r]
    if s[l]==s[r]: dp[l][r] = dp[l+1][r-1] + 2
    else: dp[l][r] = max(dp[l+1][r], dp[l][r-1])
    """
    n = len(s)
    dp = [[0] * n for _ in range(n)]

    for i in range(n):
        dp[i][i] = 1                    # single char is palindrome of length 1

    for length in range(2, n + 1):
        for l in range(n - length + 1):
            r = l + length - 1
            if s[l] == s[r]:
                dp[l][r] = dp[l+1][r-1] + 2
            else:
                dp[l][r] = max(dp[l+1][r], dp[l][r-1])

    return dp[0][n-1]


def min_cost_palindrome_cuts(s):
    """Min cuts to partition s into palindromes. (LC #132)"""
    n = len(s)

    # Precompute isPalin[i][j]
    is_palin = [[False] * n for _ in range(n)]
    for i in range(n):
        is_palin[i][i] = True
    for length in range(2, n + 1):
        for l in range(n - length + 1):
            r = l + length - 1
            if s[l] == s[r]:
                is_palin[l][r] = (length == 2 or is_palin[l+1][r-1])

    # dp[i] = min cuts for s[:i+1]
    dp = list(range(n))                 # worst case: cut every char

    for i in range(1, n):
        if is_palin[0][i]:
            dp[i] = 0                   # whole prefix is palindrome
            continue
        for j in range(1, i + 1):
            if is_palin[j][i]:
                dp[i] = min(dp[i], dp[j-1] + 1)

    return dp[n-1]


# ─────────────────────────────────────────────
# TESTS
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=== DYNAMIC PROGRAMMING 1D ===")

    print(f"Climbing stairs n=5: {climbing_stairs(5)}")          # 8
    print(f"House robber [2,7,9,3,1]: {house_robber([2,7,9,3,1])}")  # 12
    print(f"House robber circular [2,3,2]: {house_robber_circular([2,3,2])}")  # 3

    print(f"Coin change [1,5,6,9] amount=11: {coin_change([1,5,6,9], 11)}")  # 2
    print(f"Coin ways [1,2,5] amount=5: {coin_change_ways([1,2,5], 5)}")  # 4

    print(f"LIS [10,9,2,5,3,7,101,18]: {longest_increasing_subsequence([10,9,2,5,3,7,101,18])}")  # 4
    print(f"LIS (O(nlogn)) same: {lis_binary_search([10,9,2,5,3,7,101,18])}")  # 4

    print(f"Word break 'leetcode' ['leet','code']: {word_break('leetcode', ['leet','code'])}")  # True
    print(f"Partition equal sum [1,5,11,5]: {partition_equal_subset_sum([1,5,11,5])}")  # True

    print(f"LPS 'bbbab': {longest_palindromic_subsequence('bbbab')}")  # 4
    print(f"Min cuts 'aab': {min_cost_palindrome_cuts('aab')}")        # 1
