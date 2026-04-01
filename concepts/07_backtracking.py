"""
╔══════════════════════════════════════════════════════════════════╗
║         CONCEPT: BACKTRACKING                                   ║
╠══════════════════════════════════════════════════════════════════╣
║ WHEN TO USE:                                                    ║
║  - Generate all subsets, permutations, combinations             ║
║  - Constraint satisfaction (N-Queens, Sudoku)                   ║
║  - Path finding with constraints                                ║
║  - Word search in grid                                          ║
║                                                                  ║
║ KEY IDEA:                                                        ║
║  Try → Recurse → UNDO (backtrack).                             ║
║  Build solution incrementally; abandon when constraint violated. ║
║                                                                  ║
║ TEMPLATE SKELETON:                                               ║
║  def backtrack(start, current):                                 ║
║      if base_case: results.append(current[:])                  ║
║      for choice in choices:                                     ║
║          make_choice(choice)        # choose                    ║
║          backtrack(next, current)   # explore                  ║
║          undo_choice(choice)        # unchoose (backtrack)      ║
╚══════════════════════════════════════════════════════════════════╝
"""

# ─────────────────────────────────────────────
# PATTERN 1: SUBSETS (Power Set)
# ─────────────────────────────────────────────
# Each element has 2 choices: include or not.
# Tree: at each level, branch into include/skip.

def subsets(nums):
    """All subsets of a set of distinct integers. (LC #78)"""
    result = []

    def backtrack(start, current):
        result.append(current[:])       # every node is a valid subset

        for i in range(start, len(nums)):
            current.append(nums[i])     # CHOOSE
            backtrack(i + 1, current)   # EXPLORE (move past i)
            current.pop()               # UNCHOOSE

    backtrack(0, [])
    return result


def subsets_with_duplicates(nums):
    """Subsets when input has duplicates. (LC #90)"""
    nums.sort()
    result = []

    def backtrack(start, current):
        result.append(current[:])

        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue                # skip duplicate branches at same level
            current.append(nums[i])
            backtrack(i + 1, current)
            current.pop()

    backtrack(0, [])
    return result


# ─────────────────────────────────────────────
# PATTERN 2: COMBINATIONS
# ─────────────────────────────────────────────

def combinations(n, k):
    """All k-sized combinations from 1..n. (LC #77)"""
    result = []

    def backtrack(start, current):
        if len(current) == k:
            result.append(current[:])
            return

        # Pruning: need k-len(current) more elements from [start..n]
        for i in range(start, n + 1):
            current.append(i)
            backtrack(i + 1, current)
            current.pop()

    backtrack(1, [])
    return result


def combination_sum(candidates, target):
    """Combos summing to target, reusing elements. (LC #39)"""
    candidates.sort()
    result = []

    def backtrack(start, current, remaining):
        if remaining == 0:
            result.append(current[:])
            return

        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break                   # pruning: sorted, rest are bigger

            current.append(candidates[i])
            backtrack(i, current, remaining - candidates[i])  # i (not i+1) → reuse allowed
            current.pop()

    backtrack(0, [], target)
    return result


def combination_sum_no_reuse(candidates, target):
    """Combos summing to target, each element used at most once. (LC #40)"""
    candidates.sort()
    result = []

    def backtrack(start, current, remaining):
        if remaining == 0:
            result.append(current[:])
            return

        for i in range(start, len(candidates)):
            if i > start and candidates[i] == candidates[i - 1]:
                continue                # skip same value at same depth
            if candidates[i] > remaining:
                break

            current.append(candidates[i])
            backtrack(i + 1, current, remaining - candidates[i])
            current.pop()

    backtrack(0, [], target)
    return result


# ─────────────────────────────────────────────
# PATTERN 3: PERMUTATIONS
# ─────────────────────────────────────────────
# Unlike subsets, order matters. Use a visited set.

def permutations(nums):
    """All permutations of distinct integers. (LC #46)"""
    result = []
    used = [False] * len(nums)

    def backtrack(current):
        if len(current) == len(nums):
            result.append(current[:])
            return

        for i in range(len(nums)):
            if used[i]:
                continue
            used[i] = True
            current.append(nums[i])
            backtrack(current)
            current.pop()
            used[i] = False

    backtrack([])
    return result


def permutations_with_duplicates(nums):
    """All unique permutations with duplicates. (LC #47)"""
    nums.sort()
    result = []
    used = [False] * len(nums)

    def backtrack(current):
        if len(current) == len(nums):
            result.append(current[:])
            return

        for i in range(len(nums)):
            if used[i]:
                continue
            # Skip: same value as previous AND previous was not used
            # (means we're at same level, picking same value again)
            if i > 0 and nums[i] == nums[i-1] and not used[i-1]:
                continue
            used[i] = True
            current.append(nums[i])
            backtrack(current)
            current.pop()
            used[i] = False

    backtrack([])
    return result


# ─────────────────────────────────────────────
# PATTERN 4: GRID / WORD SEARCH
# ─────────────────────────────────────────────
# Mark cell visited, explore 4 directions, unmark (backtrack).

def word_search(board, word):
    """Find if word exists in grid. (LC #79)"""
    rows, cols = len(board), len(board[0])

    def dfs(r, c, idx):
        if idx == len(word):
            return True
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return False
        if board[r][c] != word[idx]:
            return False

        temp = board[r][c]
        board[r][c] = '#'           # MARK visited

        found = (dfs(r+1, c, idx+1) or dfs(r-1, c, idx+1) or
                 dfs(r, c+1, idx+1) or dfs(r, c-1, idx+1))

        board[r][c] = temp          # UNMARK (backtrack)
        return found

    for r in range(rows):
        for c in range(cols):
            if dfs(r, c, 0):
                return True
    return False


# ─────────────────────────────────────────────
# PATTERN 5: N-QUEENS (Constraint Satisfaction)
# ─────────────────────────────────────────────
# Track columns, diagonals to prune invalid placements.

def solve_n_queens(n):
    """Place n queens on n×n board with no conflicts. (LC #51)"""
    result = []
    cols = set()
    pos_diag = set()    # (r + c)
    neg_diag = set()    # (r - c)

    board = [["." for _ in range(n)] for _ in range(n)]

    def backtrack(row):
        if row == n:
            result.append(["".join(r) for r in board])
            return

        for col in range(n):
            if col in cols or (row+col) in pos_diag or (row-col) in neg_diag:
                continue

            cols.add(col)
            pos_diag.add(row + col)
            neg_diag.add(row - col)
            board[row][col] = "Q"

            backtrack(row + 1)

            cols.remove(col)
            pos_diag.remove(row + col)
            neg_diag.remove(row - col)
            board[row][col] = "."

    backtrack(0)
    return result


# ─────────────────────────────────────────────
# TESTS
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=== BACKTRACKING ===")

    print(f"Subsets of [1,2,3]: {subsets([1,2,3])}")
    # [[], [1], [1,2], [1,2,3], [1,3], [2], [2,3], [3]]

    print(f"Subsets with dups [1,2,2]: {subsets_with_duplicates([1,2,2])}")
    # [[], [1], [1,2], [1,2,2], [2], [2,2]]

    print(f"Combinations C(4,2): {combinations(4, 2)}")

    print(f"Combo sum [2,3,6,7] target=7: {combination_sum([2,3,6,7], 7)}")
    # [[2,2,3], [7]]

    print(f"Permutations [1,2,3]: {len(permutations([1,2,3]))} perms")  # 6

    board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    print(f"Word search 'ABCCED': {word_search(board, 'ABCCED')}")  # True

    queens = solve_n_queens(4)
    print(f"N-Queens n=4: {len(queens)} solutions")  # 2
    for sol in queens:
        for row in sol:
            print("  " + row)
        print()
