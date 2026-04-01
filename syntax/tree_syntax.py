# Python Tree (Binary Tree) Syntax Cheat Sheet for Interviews

# 1. NODE DEFINITION (Standard Interview)
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 2. CREATE (Instantiate Nodes & Link)
# - Tree Structure:
#        1
#       / \
#      2   3
#     / \
#    4   5
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

# 3. TRAVERSAL (In-order, Pre-order, Post-order)
# - In-order (Left, Root, Right)
def in_order(node):
    if node:
        in_order(node.left)
        print(node.val, end=" ")
        in_order(node.right)

# 4. BFS (Level-order / Queue Implementation)
from collections import deque
def bfs(root):
    if not root: return
    queue = deque([root])
    while queue:
        node = queue.popleft()
        print(node.val, end=" ")
        if node.left: queue.append(node.left)
        if node.right: queue.append(node.right)

# 5. SEARCH & READ (Recursive DFS)
def search(node, val):
    if not node: return False
    if node.val == val: return True
    return search(node.left, val) or search(node.right, val)

# 6. DELETE (Remove Node - Usually for BST only)
# For a general binary tree, "delete" is not common in interviews unless it's a BST delete.
# But you can "prune" a subtree:
# root.left.left = None # Deletes node 4

# 7. HEIGHT (Calculating)
def get_height(node):
    if not node: return 0
    return 1 + max(get_height(node.left), get_height(node.right))

print("In-order traversal:")
in_order(root)
print("\nBFS traversal:")
bfs(root)
print("\nTree height:", get_height(root))
