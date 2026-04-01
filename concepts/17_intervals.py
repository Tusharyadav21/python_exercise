"""
╔══════════════════════════════════════════════════════════════════╗
║         CONCEPT: INTERVALS                                      ║
╠══════════════════════════════════════════════════════════════════╣
║ WHEN TO USE:                                                    ║
║  - Overlapping interval detection and merging                   ║
║  - Scheduling problems (room allocation, CPU tasks)             ║
║  - Insert interval into sorted list                             ║
║  - Interval intersection                                        ║
║                                                                  ║
║ KEY IDEAS:                                                       ║
║  Sort by start time → easy overlap detection                    ║
║  Two intervals [a,b] and [c,d] overlap when: c <= b            ║
║  Merged interval: [min(a,c), max(b,d)]                         ║
║  "Events" / sweep line: track +1 at start, -1 at end          ║
╚══════════════════════════════════════════════════════════════════╝
"""

# ─────────────────────────────────────────────
# PATTERN 1: INSERT INTERVAL
# ─────────────────────────────────────────────

def insert_interval(intervals, new_interval):
    """Insert new interval into sorted non-overlapping list. (LC #57)"""
    result = []
    i = 0
    n = len(intervals)

    # Add all intervals that end before new_interval starts
    while i < n and intervals[i][1] < new_interval[0]:
        result.append(intervals[i])
        i += 1

    # Merge all overlapping intervals with new_interval
    while i < n and intervals[i][0] <= new_interval[1]:
        new_interval[0] = min(new_interval[0], intervals[i][0])
        new_interval[1] = max(new_interval[1], intervals[i][1])
        i += 1

    result.append(new_interval)

    # Add remaining intervals
    while i < n:
        result.append(intervals[i])
        i += 1

    return result


# ─────────────────────────────────────────────
# PATTERN 2: INTERVAL INTERSECTION
# ─────────────────────────────────────────────

def interval_list_intersections(A, B):
    """Find intersection of two sorted interval lists. (LC #986)"""
    i = j = 0
    result = []

    while i < len(A) and j < len(B):
        lo = max(A[i][0], B[j][0])
        hi = min(A[i][1], B[j][1])

        if lo <= hi:                    # valid intersection
            result.append([lo, hi])

        # Advance the interval that ends earlier
        if A[i][1] < B[j][1]:
            i += 1
        else:
            j += 1

    return result


# ─────────────────────────────────────────────
# PATTERN 3: SWEEP LINE (EVENT-BASED)
# ─────────────────────────────────────────────
# Convert intervals to events: +1 at start, -1 at end.
# Scan events in order, track running count.

def min_meeting_rooms_sweep(intervals):
    """Min rooms via sweep line. (LC #253)"""
    events = []
    for start, end in intervals:
        events.append((start, 1))
        events.append((end, -1))

    events.sort(key=lambda x: (x[0], x[1]))  # tie-breaking: end before start

    rooms = 0
    max_rooms = 0
    for _, delta in events:
        rooms += delta
        max_rooms = max(max_rooms, rooms)

    return max_rooms


def employee_free_time(schedules):
    """Find free time common to all employees. (LC #759)"""
    all_intervals = []
    for schedule in schedules:
        all_intervals.extend(schedule)

    all_intervals.sort()
    merged = [all_intervals[0][:]]

    for start, end in all_intervals[1:]:
        if start <= merged[-1][1]:      # overlaps
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])

    free = []
    for i in range(1, len(merged)):
        free.append([merged[i-1][1], merged[i][0]])

    return free


# ─────────────────────────────────────────────
# PATTERN 4: NON-OVERLAPPING INTERVALS (GREEDY)
# ─────────────────────────────────────────────

def non_overlapping_intervals(intervals):
    """Min intervals to remove so rest are non-overlapping. (LC #435)
    
    Sort by END. Greedy: keep intervals ending earliest.
    """
    if not intervals:
        return 0

    intervals.sort(key=lambda x: x[1])
    last_end = intervals[0][1]
    keep = 1

    for start, end in intervals[1:]:
        if start >= last_end:
            keep += 1
            last_end = end

    return len(intervals) - keep


# ─────────────────────────────────────────────
# PATTERN 5: MEETING SCHEDULE / TIME INTERVALS
# ─────────────────────────────────────────────

def can_attend_all_meetings(intervals):
    """Can attend all meetings (no overlaps)? (LC #252)"""
    intervals.sort()
    for i in range(1, len(intervals)):
        if intervals[i][0] < intervals[i-1][1]:
            return False
    return True


def points_to_burst_balloons(points):
    """Min arrows to burst all balloon intervals. (LC #452)
    
    Sort by END. Track farthest point arrow can still be at.
    Whenever new balloon starts AFTER current arrow → need new arrow.
    """
    if not points:
        return 0

    points.sort(key=lambda x: x[1])
    arrows = 1
    curr_end = points[0][1]

    for start, end in points[1:]:
        if start > curr_end:
            arrows += 1
            curr_end = end

    return arrows


# ─────────────────────────────────────────────
# PATTERN 6: INTERVAL DP (Advanced)
# ─────────────────────────────────────────────

def burst_balloons(nums):
    """Max coins bursting all balloons. (LC #312)
    
    Think in reverse: which balloon to burst LAST in range [l,r]?
    dp[l][r] = max coins in subarray nums[l..r]
    """
    nums = [1] + nums + [1]             # add boundary balloons
    n = len(nums)
    dp = [[0] * n for _ in range(n)]

    for length in range(2, n):          # length of interval
        for l in range(n - length):
            r = l + length
            for k in range(l+1, r):     # k = last balloon burst in [l,r]
                dp[l][r] = max(dp[l][r],
                               dp[l][k] + nums[l]*nums[k]*nums[r] + dp[k][r])

    return dp[0][n-1]


def strange_printer(s):
    """Min turns to print string where each turn prints consecutive same chars. (LC #664)"""
    n = len(s)
    dp = [[0]*n for _ in range(n)]

    for length in range(n-1, -1, -1):
        dp[length][length] = 1
        for r in range(length+1, n):
            dp[length][r] = dp[length][r-1] + 1  # worst case: add 1 for s[r]
            for k in range(length, r):
                if s[k] == s[r]:
                    dp[length][r] = min(dp[length][r], dp[length][k] + (dp[k+1][r-1] if k+1 <= r-1 else 0))

    return dp[0][n-1]


# ─────────────────────────────────────────────
# TESTS
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=== INTERVALS ===")

    intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]]
    new_iv = [4, 8]
    print(f"Insert [4,8] into {intervals}:")
    print(f"  {insert_interval(intervals, new_iv)}")
    # [[1,2],[3,10],[12,16]]

    A = [[0,2],[5,10],[13,23],[24,25]]
    B = [[1,5],[8,12],[15,24],[25,26]]
    print(f"Intersection of A and B: {interval_list_intersections(A, B)}")
    # [[1,2],[5,5],[8,10],[15,23],[24,24],[25,25]]

    meetings = [[0,30],[5,10],[15,20]]
    print(f"Min meeting rooms (sweep): {min_meeting_rooms_sweep(meetings)}")  # 2
    print(f"Can attend all? {can_attend_all_meetings([[7,10],[2,4]])}")  # True
    print(f"Can attend all? {can_attend_all_meetings([[0,30],[5,10]])}")  # False

    print(f"Min arrows [10,16][2,8][1,6][7,12]: {points_to_burst_balloons([[10,16],[2,8],[1,6],[7,12]])}")  # 2

    print(f"Non-overlapping removals for [[1,2],[2,3],[3,4],[1,3]]: {non_overlapping_intervals([[1,2],[2,3],[3,4],[1,3]])}")  # 1

    print(f"Burst balloons [3,1,5,8]: {burst_balloons([3,1,5,8])}")  # 167
