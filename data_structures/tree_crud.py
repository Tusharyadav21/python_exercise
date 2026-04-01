# Binary Search Tree (BST) CRUD Implementation
# Following the structure of existing data structure implementations

class BSTNode:
    """A node in a Binary Search Tree."""

    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


class BSTCRUD:
    """
    A class representing CRUD operations on a Binary Search Tree.
    """

    def __init__(self):
        """Initializes an empty BST."""
        self.root = None

    def create(self, value):
        """
        Create (Insert): Adds a new node into the BST.
        Time Complexity: O(log n) average case, O(n) worst case.
        """
        if not self.root:
            self.root = BSTNode(value)
            print(f"Created Root: {value}")
        else:
            self._create_recursive(self.root, value)
            print(f"Created: {value}")

    def _create_recursive(self, node, value):
        if value < node.value:
            if not node.left:
                node.left = BSTNode(value)
            else:
                self._create_recursive(node.left, value)
        elif value > node.value:
            if not node.right:
                node.right = BSTNode(value)
            else:
                self._create_recursive(node.right, value)
        else:
            print(f"Insert failed: {value} already exists.")

    def read(self, value):
        """
        Read (Search): Finds a value in the BST.
        Returns the value if found, else None.
        Time Complexity: O(log n) average case, O(n) worst case.
        """
        found_node = self._read_recursive(self.root, value)
        if found_node:
            print(f"Read: {value} found.")
            return found_node.value
        print(f"Read failed: {value} not found.")
        return None

    def _read_recursive(self, node, value):
        if not node:
            return None
        if node.value == value:
            return node
        elif value < node.value:
            return self._read_recursive(node.left, value)
        else:
            return self._read_recursive(node.right, value)

    def update(self, old_value, new_value):
        """
        Update: In a BST, updating usually requires deleting and then re-inserting
        to maintain the BST property. Here we do exactly that.
        Time Complexity: O(log n) average case.
        """
        if self.delete(old_value):
            self.create(new_value)
            print(f"Updated: Found {old_value}, deleted and re-inserted {new_value}")
            return True
        print(f"Update failed: {old_value} not found.")
        return False

    def delete(self, value):
        """
        Delete: Removes a node from the BST while keeping it a BST.
        Time Complexity: O(log n) average case.
        """
        if self._read_recursive(self.root, value):
            self.root = self._delete_recursive(self.root, value)
            print(f"Deleted: {value}")
            return True
        print(f"Delete failed: {value} not found.")
        return False

    def _delete_recursive(self, node, value):
        if not node:
            return None

        # Standard BST delete implementation
        if value < node.value:
            node.left = self._delete_recursive(node.left, value)
        elif value > node.value:
            node.right = self._delete_recursive(node.right, value)
        else:
            # Node to be deleted found
            # Case 1 & 2: 0 or 1 child
            if not node.left:
                return node.right
            if not node.right:
                return node.left

            # Case 3: 2 children
            # Find the inorder successor (smallest in right subtree)
            successor = self._find_min(node.right)
            node.value = successor.value
            node.right = self._delete_recursive(node.right, successor.value)

        return node

    def _find_min(self, node):
        while node.left:
            node = node.left
        return node

    def list_all(self):
        """Utility for in-order traversal (to show values in sorted order)."""
        nodes = []
        self._inorder_traversal(self.root, nodes)
        print(f"Current Tree (In-order): {nodes}")
        return nodes

    def _inorder_traversal(self, node, nodes):
        if node:
            self._inorder_traversal(node.left, nodes)
            nodes.append(node.value)
            self._inorder_traversal(node.right, nodes)


if __name__ == "__main__":
    # --- Example Usage ---
    bst = BSTCRUD()

    print("--- Create Operations ---")
    bst.create(50)
    bst.create(30)
    bst.create(70)
    bst.create(20)
    bst.create(40)

    print("\n--- Read Operation ---")
    bst.read(40)
    bst.read(99)  # Not found

    print("\n--- Update Operation ---")
    bst.update(30, 35)

    print("\n--- Delete Operation ---")
    bst.delete(70)
    bst.delete(99)  # Not found

    print("\n--- Final State ---")
    bst.list_all()
