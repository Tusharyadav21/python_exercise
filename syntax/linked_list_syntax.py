# Python Linked List (Singly) Syntax Cheat Sheet for Interviews

# 1. NODE DEFINITION (Standard Interview)
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# 2. CREATE (Instantiate Nodes)
node1 = ListNode(10)
node2 = ListNode(20)
node3 = ListNode(30)

# 3. LINKING (Append / Insert)
# - To the end: 10 -> 20 -> 30
node1.next = node2
node2.next = node3

# - In the middle: 10 -> 15 -> 20 -> 30
new_node = ListNode(15)
new_node.next = node1.next
node1.next = new_node

# 4. DELETE (Remove Node)
# - To delete "node2" (20): 10 -> 15 -> 30
# 15's next is node2, change node15.next to node2.next (30)
node1.next.next = node1.next.next.next

# 5. ITERATION / TRAVERSAL
current = node1
while current:
    print(current.val)
    current = current.next

# 6. SEARCH & FIND (Read)
current = node1
while current:
    if current.val == 15:
        print("Found node 15!")
        break
    current = current.next

# 7. LENGTH (Counting)
def get_length(head):
    length = 0
    while head:
        length += 1
        head = head.next
    return length

print("Total nodes:", get_length(node1))
