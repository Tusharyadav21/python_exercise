"""
╔══════════════════════════════════════════════════════════════════╗
║         CONCEPT: TREE TRAVERSALS & PATTERNS                     ║
╠══════════════════════════════════════════════════════════════════╣
║ WHEN TO USE:                                                    ║
║  - Tree path problems (root-to-leaf, any path)                 ║
║  - Level-order (BFS) questions                                  ║
║  - BST property problems (range, kth smallest)                  ║
║  - Tree construction from traversal orders                      ║
║                                                                  ║
║ KEY TRAVERSALS:                                                  ║
║  Inorder   (L→Root→R): sorted order for BST                   ║
║  Preorder  (Root→L→R): copy tree, serialize                    ║
║  Postorder (L→R→Root): delete tree, height calculation         ║
║  BFS (Level-order):    shortest path, level-based problems      ║
╚══════════════════════════════════════════════════════════════════╝
"""

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode({self.val})"


def build_tree(vals):
    """Build tree from level-order list (None = missing node)."""
    if not vals or vals[0] is None:
        return None
    root = TreeNode(vals[0])
    queue = deque([root])
    i = 1
    while queue and i < len(vals):
        node = queue.popleft()
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i])
            queue.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            queue.append(node.right)
        i += 1
    return root


# ─────────────────────────────────────────────
# PATTERN 1: TRAVERSALS
# ─────────────────────────────────────────────

def inorder(root):
    """Inorder: Left → Root → Right"""
    result = []
    def dfs(node):
        if not node:
            return
        dfs(node.left)
        result.append(node.val)
        dfs(node.right)
    dfs(root)
    return result


def inorder_iterative(root):
    """Iterative inorder using explicit stack."""
    result = []
    stack = []
    curr = root

    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left            # go as left as possible
        curr = stack.pop()
        result.append(curr.val)
        curr = curr.right               # try right subtree

    return result


def level_order(root):
    """BFS level-order traversal. (LC #102)"""
    if not root:
        return []
    result = []
    queue = deque([root])

    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)

    return result


# ─────────────────────────────────────────────
# PATTERN 2: HEIGHT / DEPTH PROBLEMS
# ─────────────────────────────────────────────

def max_depth(root):
    """Maximum depth of binary tree. (LC #104)"""
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


def diameter(root):
    """Longest path between any two nodes. (LC #543)
    
    At each node: diameter through here = left_height + right_height.
    Track global max.
    """
    result = [0]

    def dfs(node):
        if not node:
            return 0
        left = dfs(node.left)
        right = dfs(node.right)
        result[0] = max(result[0], left + right)    # path through this node
        return 1 + max(left, right)                  # height used by parent

    dfs(root)
    return result[0]


def is_balanced(root):
    """Check if tree is height-balanced. (LC #110)"""
    def check(node):
        if not node:
            return 0
        left = check(node.left)
        right = check(node.right)
        if left == -1 or right == -1 or abs(left - right) > 1:
            return -1               # -1 signals unbalanced
        return 1 + max(left, right)

    return check(root) != -1


# ─────────────────────────────────────────────
# PATTERN 3: PATH SUM PROBLEMS
# ─────────────────────────────────────────────

def has_path_sum(root, target):
    """Does any root-to-leaf path sum to target? (LC #112)"""
    if not root:
        return False
    if not root.left and not root.right:    # leaf node
        return root.val == target
    return (has_path_sum(root.left, target - root.val) or
            has_path_sum(root.right, target - root.val))


def max_path_sum(root):
    """Max path sum through any path in tree. (LC #124)
    
    At each node: can either continue path up OR start new path here.
    Key: path up = node.val + max(left, right, 0)
         path here = node.val + left + right (can't go to parent)
    """
    result = [float('-inf')]

    def dfs(node):
        if not node:
            return 0
        left = max(dfs(node.left), 0)   # ignore negative contributions
        right = max(dfs(node.right), 0)

        result[0] = max(result[0], node.val + left + right)  # complete path
        return node.val + max(left, right)                    # return to parent

    dfs(root)
    return result[0]


def path_sum_all(root, target):
    """All root-to-leaf paths summing to target. (LC #113)"""
    result = []

    def dfs(node, remaining, path):
        if not node:
            return
        path.append(node.val)
        if not node.left and not node.right and node.val == remaining:
            result.append(path[:])
        dfs(node.left, remaining - node.val, path)
        dfs(node.right, remaining - node.val, path)
        path.pop()

    dfs(root, target, [])
    return result


# ─────────────────────────────────────────────
# PATTERN 4: BST OPERATIONS
# ─────────────────────────────────────────────

def is_valid_bst(root):
    """Validate BST using bounds. (LC #98)"""
    def check(node, lo, hi):
        if not node:
            return True
        if not (lo < node.val < hi):
            return False
        return (check(node.left, lo, node.val) and
                check(node.right, node.val, hi))

    return check(root, float('-inf'), float('inf'))


def kth_smallest_bst(root, k):
    """Kth smallest in BST using inorder. (LC #230)"""
    count = [0]
    result = [None]

    def inorder(node):
        if not node or result[0] is not None:
            return
        inorder(node.left)
        count[0] += 1
        if count[0] == k:
            result[0] = node.val
            return
        inorder(node.right)

    inorder(root)
    return result[0]


def lowest_common_ancestor(root, p, q):
    """LCA of two nodes in BST. (LC #235)"""
    while root:
        if p.val < root.val and q.val < root.val:
            root = root.left
        elif p.val > root.val and q.val > root.val:
            root = root.right
        else:
            return root             # root is between p and q


def lowest_common_ancestor_bt(root, p, q):
    """LCA for general binary tree. (LC #236)
    
    If p and q are in different subtrees, current node is LCA.
    If both in same subtree, recurse into that subtree.
    """
    if not root or root == p or root == q:
        return root

    left = lowest_common_ancestor_bt(root.left, p, q)
    right = lowest_common_ancestor_bt(root.right, p, q)

    if left and right:
        return root                 # p in left, q in right → LCA
    return left or right            # both in same subtree


# ─────────────────────────────────────────────
# PATTERN 5: TREE CONSTRUCTION
# ─────────────────────────────────────────────

def build_from_preorder_inorder(preorder, inorder):
    """Reconstruct tree from preorder and inorder. (LC #105)
    
    preorder[0] = root.
    Find root in inorder → left of it is left subtree, right is right subtree.
    """
    if not preorder or not inorder:
        return None

    root_val = preorder[0]
    root = TreeNode(root_val)
    mid = inorder.index(root_val)   # split point in inorder

    root.left = build_from_preorder_inorder(preorder[1:mid+1], inorder[:mid])
    root.right = build_from_preorder_inorder(preorder[mid+1:], inorder[mid+1:])

    return root


# ─────────────────────────────────────────────
# TESTS
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=== TREE TRAVERSALS & PATTERNS ===")

    #       3
    #      / \
    #     9   20
    #        /  \
    #       15   7
    tree = build_tree([3, 9, 20, None, None, 15, 7])

    print(f"Inorder: {inorder(tree)}")            # [9, 3, 15, 20, 7]
    print(f"Inorder (iter): {inorder_iterative(tree)}")  # same
    print(f"Level order: {level_order(tree)}")    # [[3],[9,20],[15,7]]
    print(f"Max depth: {max_depth(tree)}")        # 3
    print(f"Diameter: {diameter(tree)}")          # 4 (9→3→20→15 or 9→3→20→7)

    tree2 = build_tree([1, 2, 2, 3, 3, None, None, 4, 4])
    print(f"Is balanced (should be False): {is_balanced(tree2)}")

    path_tree = build_tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1])
    print(f"Has path sum 22: {has_path_sum(path_tree, 22)}")  # True

    max_path_tree = build_tree([-10, 9, 20, None, None, 15, 7])
    print(f"Max path sum: {max_path_sum(max_path_tree)}")  # 42

    bst = build_tree([5, 3, 6, 2, 4, None, None])
    print(f"Valid BST: {is_valid_bst(bst)}")      # True
    print(f"3rd smallest in BST: {kth_smallest_bst(bst, 3)}")  # 4

    preorder = [3, 9, 20, 15, 7]
    inorder_arr = [9, 3, 15, 20, 7]
    reconstructed = build_from_preorder_inorder(preorder, inorder_arr)
    print(f"Reconstructed tree level order: {level_order(reconstructed)}")
    # [[3],[9,20],[15,7]]
