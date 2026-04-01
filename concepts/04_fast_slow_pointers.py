"""
╔══════════════════════════════════════════════════════════════════╗
║         CONCEPT: FAST & SLOW POINTERS (Floyd's Algorithm)      ║
╠══════════════════════════════════════════════════════════════════╣
║ WHEN TO USE:                                                    ║
║  - Cycle detection in linked list or array                      ║
║  - Finding middle of linked list                                ║
║  - Finding kth element from end                                 ║
║  - Detecting duplicate numbers (array as implicit linked list)  ║
║                                                                  ║
║ KEY IDEA:                                                        ║
║  Two pointers: slow moves 1 step, fast moves 2 steps.          ║
║  If cycle exists → they will eventually meet.                   ║
║  If no cycle → fast reaches end.                                ║
╚══════════════════════════════════════════════════════════════════╝
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# ─────────────────────────────────────────────
# PATTERN 1: CYCLE DETECTION
# ─────────────────────────────────────────────
# slow: A → B → C → D → E → C (meet at E or C?)
# fast: A → C → E → C → E ...
# They meet inside the cycle.
#
# PROOF: Fast gains 1 step per iteration on slow.
# If cycle length L, they meet after at most L more steps.

def has_cycle(head):
    """Detect cycle in linked list. (LC #141)"""
    slow = fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True

    return False


def find_cycle_start(head):
    """Find the node where cycle begins. (LC #142)
    
    MATH INSIGHT:
    Let: dist_to_cycle_start = a
         dist_from_start_to_meeting = b  
         remaining_cycle_len = c
    
    When slow & fast meet: slow = a+b, fast = a+b+c+b = a+2b+c
    Since fast = 2*slow: a+2b+c = 2(a+b) → c = a
    
    So: move one pointer to head, keep other at meeting point.
    Move both 1 step → they meet at cycle start!
    """
    slow = fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break
    else:
        return None                     # no cycle

    # Reset one pointer to head
    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next

    return slow                         # cycle start node


# ─────────────────────────────────────────────
# PATTERN 2: FIND MIDDLE
# ─────────────────────────────────────────────
# When fast reaches end, slow is at middle.
# Works because fast moves 2x as fast.
#
# [A → B → C → D → E → null]
#  s         s        null
#       f              f (out)

def find_middle(head):
    """Find middle node of linked list. (LC #876)"""
    slow = fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    return slow                         # middle (or right-middle if even)


# ─────────────────────────────────────────────
# PATTERN 3: KTH FROM END
# ─────────────────────────────────────────────
# Move fast k steps ahead, then move both together.
# When fast hits end, slow is at kth from end.

def remove_nth_from_end(head, n):
    """Remove nth node from end. (LC #19)"""
    dummy = ListNode(0, head)
    slow = fast = dummy

    # Move fast n+1 steps ahead
    for _ in range(n + 1):
        fast = fast.next

    while fast:
        slow = slow.next
        fast = fast.next

    # slow.next is the node to remove
    slow.next = slow.next.next

    return dummy.next


# ─────────────────────────────────────────────
# PATTERN 4: DUPLICATE DETECTION IN ARRAY
# ─────────────────────────────────────────────
# Array [1..n] with one duplicate → treat as linked list
# nums[i] → go to index nums[i] (like a next pointer)
# Duplicate means two nodes point to same index → cycle!

def find_duplicate(nums):
    """Find duplicate in array [1..n] without modifying array. (LC #287)
    
    WHY it's a cycle:
    nums = [1,3,4,2,2]
    0→1→3→2→4→2→4→...  (2 appears twice → cycle at 2)
    """
    slow = fast = nums[0]

    # Phase 1: Detect cycle
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break

    # Phase 2: Find entrance (same math as find_cycle_start)
    slow = nums[0]
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]

    return slow


# ─────────────────────────────────────────────
# PATTERN 5: HAPPY NUMBER
# ─────────────────────────────────────────────
# Happy number → eventually reaches 1 (no cycle)
# Non-happy → gets stuck in cycle

def is_happy(n):
    """Determine if n is a happy number. (LC #202)"""
    def digit_square_sum(x):
        total = 0
        while x:
            d = x % 10
            total += d * d
            x //= 10
        return total

    slow = n
    fast = digit_square_sum(n)

    while fast != 1 and slow != fast:
        slow = digit_square_sum(slow)
        fast = digit_square_sum(digit_square_sum(fast))

    return fast == 1


# ─────────────────────────────────────────────
# HELPER: Build linked list from list
# ─────────────────────────────────────────────
def build_list(vals, cycle_pos=-1):
    """Build linked list, optionally add cycle at cycle_pos index."""
    if not vals:
        return None
    nodes = [ListNode(v) for v in vals]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if cycle_pos != -1:
        nodes[-1].next = nodes[cycle_pos]
    return nodes[0]


# ─────────────────────────────────────────────
# TESTS
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=== FAST & SLOW POINTERS ===")

    head = build_list([3, 2, 0, -4], cycle_pos=1)
    print(f"Has cycle (should be True): {has_cycle(head)}")

    cycle_node = find_cycle_start(head)
    print(f"Cycle starts at val (should be 2): {cycle_node.val if cycle_node else None}")

    head2 = build_list([1, 2, 3, 4, 5])
    print(f"Middle of 5 nodes (should be 3): {find_middle(head2).val}")

    head3 = build_list([1, 2, 3, 4, 5])
    new_head = remove_nth_from_end(head3, 2)
    vals = []
    cur = new_head
    while cur:
        vals.append(cur.val)
        cur = cur.next
    print(f"Remove 2nd from end of [1..5] (should be [1,2,3,5]): {vals}")

    print(f"Find duplicate in [1,3,4,2,2] (should be 2): {find_duplicate([1,3,4,2,2])}")
    print(f"Is 19 happy? (should be True): {is_happy(19)}")
    print(f"Is 2 happy? (should be False): {is_happy(2)}")
