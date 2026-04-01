"""
╔══════════════════════════════════════════════════════════════════╗
║         CONCEPT: MONOTONIC STACK / QUEUE                       ║
╠══════════════════════════════════════════════════════════════════╣
║ WHEN TO USE:                                                    ║
║  - "Next Greater / Smaller Element"                             ║
║  - Histogram / water trapping problems                          ║
║  - Sliding window maximum/minimum                               ║
║  - Buildings with ocean view                                    ║
║                                                                  ║
║ KEY IDEA:                                                        ║
║  Maintain a stack that is always increasing OR decreasing.      ║
║  Push element → pop elements that violate the monotonic order.  ║
║  Popped elements triggered the answer for those positions.      ║
║                                                                  ║
║ STACK vs QUEUE:                                                  ║
║  Stack  → for "nearest" comparisons (pop from top)             ║
║  Deque  → for sliding window max/min (pop from both ends)       ║
╚══════════════════════════════════════════════════════════════════╝
"""

from collections import deque

# ─────────────────────────────────────────────
# PATTERN 1: MONOTONIC DECREASING STACK
# ─────────────────────────────────────────────
# Stack holds elements in decreasing order (top is smallest).
# When new element is LARGER → it "beats" top → pop and record answer.

def next_greater_element(nums):
    """Next greater element for each position. (LC #496)
    
    Insight: When we see a bigger element, all stack elements
    that are smaller have found their answer.
    
    Stack state (decreasing):  [5, 3, 2]
    New element = 4  →  pop 2 (answer=4), pop 3 (answer=4), keep 5
    """
    result = [-1] * len(nums)
    stack = []                          # stores indices

    for i in range(len(nums)):
        while stack and nums[stack[-1]] < nums[i]:
            idx = stack.pop()
            result[idx] = nums[i]       # nums[i] is the next greater
        stack.append(i)

    return result


def daily_temperatures(temps):
    """Days until warmer temperature. (LC #739)"""
    result = [0] * len(temps)
    stack = []                          # indices of unresolved days

    for i, temp in enumerate(temps):
        while stack and temps[stack[-1]] < temp:
            idx = stack.pop()
            result[idx] = i - idx       # gap = distance to warmer day
        stack.append(i)

    return result


# ─────────────────────────────────────────────
# PATTERN 2: MONOTONIC INCREASING STACK
# ─────────────────────────────────────────────
# Stack holds increasing order (top is largest).
# When new element is SMALLER → it beats top → pop and calculate area/span.

def largest_rectangle_histogram(heights):
    """Largest rectangle in histogram. (LC #84)
    
    WHY increasing stack?
    When we see a shorter bar, bars taller than it on the stack
    CANNOT extend further right. Calculate their max area now.
    
    Key: for a popped bar h, width = current_i - stack_top - 1
    """
    stack = []                          # (index, height)
    max_area = 0

    for i, h in enumerate(heights):
        start = i
        while stack and stack[-1][1] > h:
            idx, height = stack.pop()
            width = i - idx             # can extend from idx to current i
            max_area = max(max_area, height * width)
            start = idx                 # this bar can extend left too

        stack.append((start, h))

    # Remaining bars extend to the end
    for idx, height in stack:
        width = len(heights) - idx
        max_area = max(max_area, height * width)

    return max_area


def trap_rainwater(height):
    """Trapping rain water. (LC #42)
    
    Stack approach: water fills between bars like valleys.
    When we find a bar taller than the top, we have a complete valley.
    
    [top-1] ← water fills here → [current]
         ↑ bottom (popped)
    """
    stack = []
    water = 0

    for i, h in enumerate(height):
        while stack and height[stack[-1]] <= h:
            bottom = stack.pop()                   # valley floor
            if not stack:
                break
            left = stack[-1]                       # left wall
            width = i - left - 1
            bounded_height = min(height[left], h) - height[bottom]
            water += width * bounded_height

        stack.append(i)

    return water


# ─────────────────────────────────────────────
# PATTERN 3: SLIDING WINDOW MAXIMUM (DEQUE)
# ─────────────────────────────────────────────
# Deque maintains indices of useful candidates.
# Front = max of current window. Remove expired and smaller elements.
#
#  [front (max)  ← ... ← back (smallest)]   decreasing deque

def sliding_window_maximum(nums, k):
    """Max in every sliding window of size k. (LC #239)
    
    Deque invariant: decreasing order of values.
    - Remove from FRONT if index is out of window.
    - Remove from BACK if back element ≤ new element (useless).
    """
    dq = deque()                        # stores indices
    result = []

    for i, num in enumerate(nums):
        # Remove expired indices (outside window)
        while dq and dq[0] < i - k + 1:
            dq.popleft()

        # Remove smaller elements from back (they can never be max)
        while dq and nums[dq[-1]] < num:
            dq.pop()

        dq.append(i)

        if i >= k - 1:
            result.append(nums[dq[0]])  # front is always the max

    return result


def sliding_window_minimum(nums, k):
    """Min in every sliding window of size k. (variant)"""
    dq = deque()                        # monotonic INCREASING deque
    result = []

    for i, num in enumerate(nums):
        while dq and dq[0] < i - k + 1:
            dq.popleft()

        while dq and nums[dq[-1]] > num:    # remove larger (useless for min)
            dq.pop()

        dq.append(i)

        if i >= k - 1:
            result.append(nums[dq[0]])

    return result


# ─────────────────────────────────────────────
# PATTERN 4: STACK FOR SPAN / PREVIOUS SMALLER
# ─────────────────────────────────────────────

def stock_span(prices):
    """Consecutive days price was ≤ today. (LC #901)"""
    stack = []                          # (price, span)
    result = []

    for price in prices:
        span = 1
        while stack and stack[-1][0] <= price:
            span += stack.pop()[1]      # absorb spans of smaller/equal days
        stack.append((price, span))
        result.append(span)

    return result


# ─────────────────────────────────────────────
# TESTS
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=== MONOTONIC STACK / QUEUE ===")

    print(f"Next greater [2,1,2,4,3]: {next_greater_element([2,1,2,4,3])}")
    # [4, 2, 4, -1, -1]

    print(f"Daily temps [73,74,75,71,69,72,76,73]: {daily_temperatures([73,74,75,71,69,72,76,73])}")
    # [1, 1, 4, 2, 1, 1, 0, 0]

    print(f"Largest rect [2,1,5,6,2,3]: {largest_rectangle_histogram([2,1,5,6,2,3])}")
    # 10

    print(f"Trap water [0,1,0,2,1,0,1,3,2,1,2,1]: {trap_rainwater([0,1,0,2,1,0,1,3,2,1,2,1])}")
    # 6

    print(f"Sliding max [1,3,-1,-3,5,3,6,7] k=3: {sliding_window_maximum([1,3,-1,-3,5,3,6,7], 3)}")
    # [3, 3, 5, 5, 6, 7]

    print(f"Stock span [100,80,60,70,60,75,85]: {stock_span([100,80,60,70,60,75,85])}")
    # [1, 1, 1, 2, 1, 4, 6]
