"""
╔══════════════════════════════════════════════════════════════════╗
║         CONCEPT: DYNAMIC PROGRAMMING (2D)                       ║
╠══════════════════════════════════════════════════════════════════╣
║ WHEN TO USE:                                                    ║
║  - Two sequences being compared (LCS, Edit Distance)            ║
║  - Grid path problems (unique paths, minimum path sum)          ║
║  - Knapsack-style problems (weight + value dimensions)          ║
║                                                                  ║
║ KEY IDEA:                                                        ║
║  dp[i][j] = answer considering first i of A and first j of B.  ║
║  Fill table row by row; each cell uses previously computed cells.║
║                                                                  ║
║ VISUALIZATION: dp table fills like                              ║
║    "" a b c d                                                   ║
║ "" [0  0  0  0  0]                                              ║
║  a [0  1  1  1  1]                                              ║
║  c [0  1  1  2  2]                                              ║
║  e [0  1  1  2  2]    ← LCS("abc","ace") = 3                   ║
╚══════════════════════════════════════════════════════════════════╝
"""

# ─────────────────────────────────────────────
# PATTERN 1: GRID DP
# ─────────────────────────────────────────────
# Move through a grid; only go right and down.

def unique_paths(m, n):
    """Count unique paths from top-left to bottom-right. (LC #62)
    
    dp[i][j] = paths to reach (i,j) = dp[i-1][j] + dp[i][j-1]
    """
    dp = [[1] * n for _ in range(m)]   # first row and col = 1 (only one way)

    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i-1][j] + dp[i][j-1]

    return dp[m-1][n-1]


def min_path_sum(grid):
    """Min sum path from top-left to bottom-right. (LC #64)"""
    m, n = len(grid), len(grid[0])
    dp = [[0] * n for _ in range(m)]
    dp[0][0] = grid[0][0]

    for j in range(1, n):
        dp[0][j] = dp[0][j-1] + grid[0][j]
    for i in range(1, m):
        dp[i][0] = dp[i-1][0] + grid[i][0]

    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = min(dp[i-1][j], dp[i][j-1]) + grid[i][j]

    return dp[m-1][n-1]


def triangle_min_path(triangle):
    """Min path sum from top to bottom in triangle. (LC #120)
    
    Work bottom-up: at each cell, add min of two children below.
    """
    dp = triangle[-1][:]                # start from bottom row

    for i in range(len(triangle) - 2, -1, -1):
        for j in range(len(triangle[i])):
            dp[j] = triangle[i][j] + min(dp[j], dp[j+1])

    return dp[0]


# ─────────────────────────────────────────────
# PATTERN 2: TWO-SEQUENCE DP
# ─────────────────────────────────────────────
# Compare two strings/arrays char by char.

def longest_common_subsequence(text1, text2):
    """LCS of two strings. (LC #1143)
    
    if text1[i] == text2[j]: dp[i][j] = dp[i-1][j-1] + 1
    else: dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    
    Match → diagonal + 1
    No match → take best of left or up
    """
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    return dp[m][n]


def edit_distance(word1, word2):
    """Min operations (insert, delete, replace) to convert word1→word2. (LC #72)
    
    if chars match: dp[i][j] = dp[i-1][j-1] (no op needed)
    else: dp[i][j] = 1 + min(
        dp[i-1][j],     # delete from word1
        dp[i][j-1],     # insert into word1
        dp[i-1][j-1]   # replace in word1
    )
    """
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][0] = i            # delete all chars of word1
    for j in range(n + 1):
        dp[0][j] = j            # insert all chars of word2

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])

    return dp[m][n]


def shortest_common_supersequence(str1, str2):
    """SCS = len(str1) + len(str2) - LCS. Also find actual string."""
    m, n = len(str1), len(str2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if str1[i-1] == str2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    # Backtrack to build SCS
    result = []
    i, j = m, n
    while i > 0 and j > 0:
        if str1[i-1] == str2[j-1]:
            result.append(str1[i-1])
            i -= 1; j -= 1
        elif dp[i-1][j] > dp[i][j-1]:
            result.append(str1[i-1])
            i -= 1
        else:
            result.append(str2[j-1])
            j -= 1
    result.extend(str1[:i][::-1])
    result.extend(str2[:j][::-1])

    return "".join(reversed(result))


# ─────────────────────────────────────────────
# PATTERN 3: KNAPSACK (0/1)
# ─────────────────────────────────────────────
# For each item: include (weight allows) or skip.

def knapsack_01(weights, values, capacity):
    """0/1 Knapsack — item can't be reused. (Classic)
    
    dp[i][w] = max value using first i items with capacity w
    if weight[i] <= w: dp[i][w] = max(dp[i-1][w], val[i] + dp[i-1][w-wt[i]])
    else: dp[i][w] = dp[i-1][w]
    """
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(capacity + 1):
            dp[i][w] = dp[i-1][w]              # skip item i
            if weights[i-1] <= w:
                dp[i][w] = max(dp[i][w],
                               values[i-1] + dp[i-1][w - weights[i-1]])

    return dp[n][capacity]


def knapsack_01_optimized(weights, values, capacity):
    """Space-optimized 0/1 Knapsack using 1D dp.
    
    KEY: iterate w from RIGHT to LEFT to avoid using same item twice!
    (Left-to-right would use updated values = unbounded knapsack)
    """
    dp = [0] * (capacity + 1)

    for i in range(len(weights)):
        for w in range(capacity, weights[i] - 1, -1):  # reverse!
            dp[w] = max(dp[w], values[i] + dp[w - weights[i]])

    return dp[capacity]


# ─────────────────────────────────────────────
# PATTERN 4: DISTINCT SUBSEQUENCES
# ─────────────────────────────────────────────

def num_distinct_subsequences(s, t):
    """Count distinct subsequences of s that equal t. (LC #115)
    
    dp[i][j] = count of ways s[:i] contains t[:j] as subseq
    if s[i]==t[j]: dp[i][j] = dp[i-1][j-1] + dp[i-1][j]
                    (use s[i] to match t[j]) + (skip s[i])
    else: dp[i][j] = dp[i-1][j]  (must skip s[i])
    """
    m, n = len(s), len(t)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][0] = 1                # empty t is always a subseq

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            dp[i][j] = dp[i-1][j]
            if s[i-1] == t[j-1]:
                dp[i][j] += dp[i-1][j-1]

    return dp[m][n]


# ─────────────────────────────────────────────
# PATTERN 5: MATRIX DP (Island / Square problems)
# ─────────────────────────────────────────────

def maximal_square(matrix):
    """Largest square of 1s in binary matrix. (LC #221)
    
    dp[i][j] = side length of largest square with bottom-right at (i,j)
    if matrix[i][j] == '1':
        dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1
    
    WHY min? All three neighbors must be the same size square.
    """
    if not matrix:
        return 0
    m, n = len(matrix), len(matrix[0])
    dp = [[0] * n for _ in range(m)]
    max_side = 0

    for i in range(m):
        for j in range(n):
            if matrix[i][j] == '1':
                if i == 0 or j == 0:
                    dp[i][j] = 1
                else:
                    dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1
                max_side = max(max_side, dp[i][j])

    return max_side * max_side


# ─────────────────────────────────────────────
# TESTS
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=== DYNAMIC PROGRAMMING 2D ===")

    print(f"Unique paths 3x7: {unique_paths(3, 7)}")           # 28

    grid = [[1,3,1],[1,5,1],[4,2,1]]
    print(f"Min path sum: {min_path_sum(grid)}")               # 7

    triangle = [[2],[3,4],[6,5,7],[4,1,8,3]]
    print(f"Triangle min path: {triangle_min_path(triangle)}")  # 11

    print(f"LCS 'ABCBDAB' vs 'BDCAB': {longest_common_subsequence('ABCBDAB', 'BDCAB')}")  # 4
    print(f"Edit distance 'horse' → 'ros': {edit_distance('horse', 'ros')}")  # 3
    print(f"SCS 'abac' 'cab': {shortest_common_supersequence('abac', 'cab')}")  # cabac

    print(f"0/1 Knapsack wt=[1,3,4,5] val=[1,4,5,7] cap=7: {knapsack_01([1,3,4,5],[1,4,5,7],7)}")  # 9
    print(f"  (optimized): {knapsack_01_optimized([1,3,4,5],[1,4,5,7],7)}")  # 9

    print(f"Distinct subseq 'rabbbit' in 'rabbit': {num_distinct_subsequences('rabbbit', 'rabbit')}")  # 3

    mat = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]
    print(f"Maximal square area: {maximal_square(mat)}")       # 4
