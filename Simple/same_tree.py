# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSameTree(self, p: TreeNode, q: TreeNode) -> bool:
        print(self)
        if p:
            print(p.val)
        if q:
            print(q.val)
        # If both nodes are None, they are the same
        if not p and not q:
            return True
        # If only one node is None, or their values are different, they are not the same
        if not p or not q or p.val != q.val:
            return False

        # Recursively check the left and right subtrees
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)


# Helper function to build a TreeNode from a list representation
def build_tree(data):
    if not data:
        return None
    root = TreeNode(data[0])
    queue = [root]
    i = 1
    while i < len(data):
        node = queue.pop(0)
        # Left child
        if data[i] is not None:
            node.left = TreeNode(data[i])
            queue.append(node.left)
        i += 1
        # Right child
        if i < len(data) and data[i] is not None:
            node.right = TreeNode(data[i])
            queue.append(node.right)
        i += 1
    return root


# --- Manual Test Cases ---
if __name__ == "__main__":
    solution = Solution()

    # Test Case 1: Identical Trees
    p1 = build_tree([1, 2, 3])
    q1 = build_tree([1, 2, 3])
    result1 = solution.isSameTree(p1, q1)
    # print(f"Test Case 1 (Identical Trees):")
    # print(f"  Result: {result1}")
    # print(f"  Expected: True")
    # print("-" * 20)

    # # Test Case 2: Different structures
    # p2 = build_tree([1, 2])
    # q2 = build_tree([1, None, 2])
    # result2 = solution.isSameTree(p2, q2)
    # print(f"Test Case 2 (Different Structures):")
    # print(f"  Result: {result2}")
    # print(f"  Expected: False")
    # print("-" * 20)

    # # Test Case 3: Different values
    # p3 = build_tree([1, 2, 1])
    # q3 = build_tree([1, 1, 2])
    # result3 = solution.isSameTree(p3, q3)
    # print(f"Test Case 3 (Different Values):")
    # print(f"  Result: {result3}")
    # print(f"  Expected: False")
    # print("-" * 20)

    # # Test Case 4: Empty Trees
    # p4 = build_tree([])
    # q4 = build_tree([])
    # result4 = solution.isSameTree(p4, q4)
    # print(f"Test Case 4 (Empty Trees):")
    # print(f"  Result: {result4}")
    # print(f"  Expected: True")
    # print("-" * 20)

    # # Test Case 5: One empty, one not
    # p5 = build_tree([1])
    # q5 = build_tree([])
    # result5 = solution.isSameTree(p5, q5)
    # print(f"Test Case 5 (One empty, one not):")
    # print(f"  Result: {result5}")
    # print(f"  Expected: False")
    # print("-" * 20)
