"""
╔══════════════════════════════════════════════════════════════════╗
║         CONCEPT: HEAP / PRIORITY QUEUE                          ║
╠══════════════════════════════════════════════════════════════════╣
║ WHEN TO USE:                                                    ║
║  - "Top K" elements (largest, smallest, most frequent)          ║
║  - Streaming data: running median                               ║
║  - Greedy with priority (task scheduling, Dijkstra)             ║
║  - Merge K sorted lists/arrays                                  ║
║                                                                  ║
║ KEY IDEA:                                                        ║
║  Python heapq is MIN-HEAP by default.                           ║
║  For MAX-HEAP: negate values (push -x, return -pop())          ║
║  heappush: O(log n), heappop: O(log n), peek: O(1)             ║
╚══════════════════════════════════════════════════════════════════╝
"""

import heapq
from collections import Counter, defaultdict

# ─────────────────────────────────────────────
# PATTERN 1: TOP K ELEMENTS
# ─────────────────────────────────────────────

def top_k_frequent(nums, k):
    """K most frequent elements. (LC #347)
    
    Strategy: use min-heap of size k.
    When heap size > k, pop the smallest frequency.
    At end, heap contains top k frequent elements.
    """
    count = Counter(nums)
    heap = []

    for num, freq in count.items():
        heapq.heappush(heap, (freq, num))
        if len(heap) > k:
            heapq.heappop(heap)         # remove least frequent

    return [num for _, num in heap]


def kth_largest(nums, k):
    """Kth largest element in array. (LC #215)
    
    Approach: Min-heap of size k. Top of heap = kth largest.
    """
    heap = []
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)

    return heap[0]


def k_closest_points(points, k):
    """K closest points to origin. (LC #973)"""
    heap = []
    for x, y in points:
        dist = -(x*x + y*y)             # negate for max-heap behavior
        heapq.heappush(heap, (dist, x, y))
        if len(heap) > k:
            heapq.heappop(heap)

    return [[x, y] for _, x, y in heap]


# ─────────────────────────────────────────────
# PATTERN 2: RUNNING MEDIAN (TWO HEAPS)
# ─────────────────────────────────────────────
# Two heaps: max-heap for lower half, min-heap for upper half.
# Median = top of max-heap (or avg of both tops if even count).
#
#  lower_max  |  upper_min
#  [1, 2, 3]  |  [4, 5, 6]
#     top=3   |   top=4    → median = (3+4)/2 = 3.5

class MedianFinder:
    """Find median from data stream. (LC #295)"""

    def __init__(self):
        self.lower = []     # max-heap (negate to simulate)
        self.upper = []     # min-heap

    def add_num(self, num):
        # Always push to lower first
        heapq.heappush(self.lower, -num)

        # Balance: largest in lower must be ≤ smallest in upper
        if self.lower and self.upper and -self.lower[0] > self.upper[0]:
            val = -heapq.heappop(self.lower)
            heapq.heappush(self.upper, val)

        # Rebalance sizes: lower can have at most 1 more than upper
        if len(self.lower) > len(self.upper) + 1:
            val = -heapq.heappop(self.lower)
            heapq.heappush(self.upper, val)
        elif len(self.upper) > len(self.lower):
            val = heapq.heappop(self.upper)
            heapq.heappush(self.lower, -val)

    def find_median(self):
        if len(self.lower) > len(self.upper):
            return float(-self.lower[0])
        return (-self.lower[0] + self.upper[0]) / 2.0


# ─────────────────────────────────────────────
# PATTERN 3: MERGE K SORTED LISTS
# ─────────────────────────────────────────────
# Push first element of each list into heap.
# Pop min → add next element of that list to heap.

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    def __lt__(self, other):
        return self.val < other.val     # needed for heap comparison


def merge_k_sorted_lists(lists):
    """Merge k sorted linked lists. (LC #23)"""
    heap = []
    for node in lists:
        if node:
            heapq.heappush(heap, node)

    dummy = ListNode(0)
    curr = dummy

    while heap:
        node = heapq.heappop(heap)
        curr.next = node
        curr = curr.next
        if node.next:
            heapq.heappush(heap, node.next)

    return dummy.next


# ─────────────────────────────────────────────
# PATTERN 4: TASK SCHEDULING
# ─────────────────────────────────────────────

def task_scheduler(tasks, n):
    """Min intervals to execute tasks with cooldown n. (LC #621)
    
    Strategy: always do the most frequent remaining task.
    Use max-heap + queue to manage cooldowns.
    """
    count = Counter(tasks)
    max_heap = [-cnt for cnt in count.values()]
    heapq.heapify(max_heap)

    time = 0
    queue = []      # (available_time, count)

    while max_heap or queue:
        time += 1

        if max_heap:
            cnt = 1 + heapq.heappop(max_heap)  # decrement count (neg)
            if cnt:
                queue.append((time + n, cnt))   # schedule when it can be used again

        if queue and queue[0][0] == time:
            heapq.heappush(max_heap, queue.pop(0)[1])

    return time


def find_k_pairs_smallest_sum(nums1, nums2, k):
    """K pairs with smallest sums from two sorted arrays. (LC #373)"""
    heap = []
    result = []

    # Start: pair each element in nums1 with nums2[0]
    for i in range(min(k, len(nums1))):
        heapq.heappush(heap, (nums1[i] + nums2[0], i, 0))

    while heap and len(result) < k:
        total, i, j = heapq.heappop(heap)
        result.append([nums1[i], nums2[j]])
        if j + 1 < len(nums2):
            heapq.heappush(heap, (nums1[i] + nums2[j+1], i, j+1))

    return result


# ─────────────────────────────────────────────
# PATTERN 5: DIJKSTRA (Weighted Shortest Path)
# ─────────────────────────────────────────────

def dijkstra(graph, start, end):
    """Shortest path in weighted graph. 
    
    graph[u] = [(weight, v), ...] 
    Complexity: O((V + E) log V)
    """
    dist = {start: 0}
    heap = [(0, start)]                 # (distance, node)

    while heap:
        d, node = heapq.heappop(heap)

        if d > dist.get(node, float('inf')):
            continue                    # stale entry, skip

        if node == end:
            return d

        for weight, neighbor in graph.get(node, []):
            new_dist = d + weight
            if new_dist < dist.get(neighbor, float('inf')):
                dist[neighbor] = new_dist
                heapq.heappush(heap, (new_dist, neighbor))

    return dist.get(end, float('inf'))


# ─────────────────────────────────────────────
# TESTS
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=== HEAP / PRIORITY QUEUE ===")

    print(f"Top 2 frequent in [1,1,1,2,2,3]: {top_k_frequent([1,1,1,2,2,3], 2)}")  # [1,2]
    print(f"3rd largest in [3,2,1,5,6,4]: {kth_largest([3,2,1,5,6,4], 3)}")  # 4

    print(f"2 closest to origin: {k_closest_points([[1,3],[-2,2],[5,8],[0,1]], 2)}")

    mf = MedianFinder()
    for n in [1, 2, 3, 4, 5]:
        mf.add_num(n)
    print(f"Running median after [1..5]: {mf.find_median()}")  # 3.0

    print(f"Task scheduler 'AABABC' n=2: {task_scheduler(list('AAABBC'), 2)}")  # 8

    graph = {
        'A': [(1,'B'),(4,'C')], 'B': [(2,'C'),(5,'D')],
        'C': [(1,'D')], 'D': []
    }
    print(f"Dijkstra A→D: {dijkstra(graph, 'A', 'D')}")  # 4 (A→B→C→D = 1+2+1)

    nums1, nums2 = [1,7,11], [2,4,6]
    print(f"3 smallest pairs sums: {find_k_pairs_smallest_sum(nums1, nums2, 3)}")  # [[1,2],[1,4],[1,6]]
