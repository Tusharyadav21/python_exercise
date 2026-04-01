"""
╔══════════════════════════════════════════════════════════════════╗
║         CONCEPT: GREEDY ALGORITHMS                              ║
╠══════════════════════════════════════════════════════════════════╣
║ WHEN TO USE:                                                    ║
║  - Locally optimal choice leads to globally optimal solution    ║
║  - Interval scheduling problems                                 ║
║  - Minimum number of operations to reach goal                   ║
║  - "Can we always do the best thing right now?"                 ║
║                                                                  ║
║ KEY IDEA:                                                        ║
║  Make the best local choice at each step.                       ║
║  No backtracking. Prove correctness with exchange argument:     ║
║  "If we swap our choice for another, the result is no better."  ║
╚══════════════════════════════════════════════════════════════════╝
"""

# ─────────────────────────────────────────────
# PATTERN 1: INTERVAL SCHEDULING
# ─────────────────────────────────────────────
# Sort by END time. Always pick the interval ending earliest.
# This leaves maximum room for future intervals.

def max_non_overlapping_intervals(intervals):
    """Max count of non-overlapping intervals. (LC #435 variant)"""
    if not intervals:
        return 0

    intervals.sort(key=lambda x: x[1])  # sort by end time
    count = 1
    last_end = intervals[0][1]

    for start, end in intervals[1:]:
        if start >= last_end:           # no overlap with last picked
            count += 1
            last_end = end

    return count


def erase_overlap_intervals(intervals):
    """Min intervals to remove to make rest non-overlapping. (LC #435)
    
    Answer = total - max_non_overlapping
    """
    if not intervals:
        return 0

    intervals.sort(key=lambda x: x[1])
    count = 1
    last_end = intervals[0][1]

    for start, end in intervals[1:]:
        if start >= last_end:
            count += 1
            last_end = end
        # else: overlapping → skip this interval (greedy remove)
        # But update last_end if current ends earlier (not needed here
        # since we sorted by end, current end is always ≥ last_end when overlapping)

    return len(intervals) - count


def merge_intervals(intervals):
    """Merge all overlapping intervals. (LC #56)"""
    intervals.sort(key=lambda x: x[0])  # sort by start time
    merged = [intervals[0]]

    for start, end in intervals[1:]:
        if start <= merged[-1][1]:      # overlaps with last merged
            merged[-1][1] = max(merged[-1][1], end)  # extend end
        else:
            merged.append([start, end])

    return merged


def meeting_rooms_ii(intervals):
    """Minimum meeting rooms needed. (LC #253)
    
    Key: sort starts and ends separately.
    Think of it as: how many meetings are happening at peak?
    """
    starts = sorted([i[0] for i in intervals])
    ends = sorted([i[1] for i in intervals])

    rooms = 0
    max_rooms = 0
    s = e = 0

    while s < len(intervals):
        if starts[s] < ends[e]:
            rooms += 1                  # new meeting starts before one ends
            s += 1
        else:
            rooms -= 1                  # a meeting ended
            e += 1
        max_rooms = max(max_rooms, rooms)

    return max_rooms


# ─────────────────────────────────────────────
# PATTERN 2: JUMP GAME (REACH/COVERAGE)
# ─────────────────────────────────────────────
# Track the farthest position reachable so far.

def can_jump(nums):
    """Can you reach last index? (LC #55)
    
    At each index i, ask: can I reach i from somewhere?
    If i > max_reach → impossible to get here.
    """
    max_reach = 0

    for i, jump in enumerate(nums):
        if i > max_reach:
            return False                # can't reach this position
        max_reach = max(max_reach, i + jump)

    return True


def jump_game_ii(nums):
    """Min jumps to reach last index. (LC #45)
    
    Greedy: within current jump range, find which jump takes you farthest.
    Like BFS levels: count how many "levels" (jumps) needed.
    """
    jumps = 0
    current_end = 0
    farthest = 0

    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])

        if i == current_end:            # exhausted current jump range
            jumps += 1
            current_end = farthest

    return jumps


# ─────────────────────────────────────────────
# PATTERN 3: ACTIVITY SELECTION / SCHEDULING
# ─────────────────────────────────────────────

def assign_cookies(children_greed, cookie_sizes):
    """Satisfy maximum children with cookies. (LC #455)
    
    Give smallest satisfying cookie to least greedy child.
    """
    children_greed.sort()
    cookie_sizes.sort()

    child = cookie = 0

    while child < len(children_greed) and cookie < len(cookie_sizes):
        if cookie_sizes[cookie] >= children_greed[child]:
            child += 1                  # child satisfied, move to next
        cookie += 1                     # try next cookie regardless

    return child


def gas_station(gas, cost):
    """Which starting station can complete the circuit? (LC #134)
    
    KEY INSIGHT: 
    1. If total gas >= total cost, a solution always exists.
    2. Start fresh from i+1 whenever running total goes negative.
    """
    total = 0
    tank = 0
    start = 0

    for i in range(len(gas)):
        gain = gas[i] - cost[i]
        tank += gain
        total += gain

        if tank < 0:
            start = i + 1              # can't start before or at i
            tank = 0

    return start if total >= 0 else -1


# ─────────────────────────────────────────────
# PATTERN 4: STRING GREEDY
# ─────────────────────────────────────────────

def partition_labels(s):
    """Partition string into max parts where each letter in one part. (LC #763)
    
    For each char, track last occurrence.
    Greedily extend current partition to last occurrence of any char seen.
    """
    last_pos = {ch: i for i, ch in enumerate(s)}
    result = []
    start = end = 0

    for i, ch in enumerate(s):
        end = max(end, last_pos[ch])    # extend partition to last occurrence
        if i == end:                    # we've reached the end of this partition
            result.append(end - start + 1)
            start = end + 1

    return result


def reorganize_string(s):
    """Rearrange so no two adjacent chars are same. (LC #767)
    
    Greedy: always place the most frequent remaining character.
    Use max-heap.
    """
    import heapq
    from collections import Counter

    count = Counter(s)
    heap = [(-cnt, ch) for ch, cnt in count.items()]
    heapq.heapify(heap)

    result = []
    prev_cnt, prev_ch = 0, ''          # track previously placed char

    while heap:
        cnt, ch = heapq.heappop(heap)

        if prev_cnt < 0:               # previous char still has remaining count
            heapq.heappush(heap, (prev_cnt, prev_ch))

        result.append(ch)
        prev_cnt, prev_ch = cnt + 1, ch  # decrement count (neg, so +1)

    res = ''.join(result)
    return res if len(res) == len(s) else ""


# ─────────────────────────────────────────────
# TESTS
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=== GREEDY ===")

    intervals = [[1,2],[2,3],[3,4],[1,3]]
    print(f"Max non-overlapping: {max_non_overlapping_intervals(intervals)}")  # 3
    print(f"Min erased: {erase_overlap_intervals(intervals)}")                 # 1

    merged_input = [[1,3],[2,6],[8,10],[15,18]]
    print(f"Merged intervals: {merge_intervals(merged_input)}")
    # [[1,6],[8,10],[15,18]]

    mtgs = [[0,30],[5,10],[15,20]]
    print(f"Meeting rooms needed: {meeting_rooms_ii(mtgs)}")  # 2

    print(f"Can jump [2,3,1,1,4]: {can_jump([2,3,1,1,4])}")   # True
    print(f"Can jump [3,2,1,0,4]: {can_jump([3,2,1,0,4])}")   # False
    print(f"Min jumps [2,3,1,1,4]: {jump_game_ii([2,3,1,1,4])}")  # 2

    print(f"Satisfy children [1,2,3] cookies [1,1]: {assign_cookies([1,2,3], [1,1])}")  # 1

    gas_arr = [1,2,3,4,5]
    cost_arr = [3,4,5,1,2]
    print(f"Gas station start: {gas_station(gas_arr, cost_arr)}")  # 3

    print(f"Partition labels 'ababcbacadefegdehijhklij': {partition_labels('ababcbacadefegdehijhklij')}")
    # [9, 7, 8]

    print(f"Reorganize 'aab': {reorganize_string('aab')}")     # 'aba'
    print(f"Reorganize 'aaab': {reorganize_string('aaab')}")   # ''
