# Single-file implementation for a Singly Linked List.


class SinglyLinkedListNode:
    """A node in a singly linked list."""

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node

    def __str__(self):
        """Returns the string representation of the node's value."""
        return str(self.value)


class SinglyLinkedList:
    """A class representing a singly linked list."""

    def __init__(self):
        """Initializes an empty singly linked list."""
        self.head = None

    def insert(self, value):
        """
        Adds a new node with the given value to the end of the list.
        Time Complexity: O(n) because it must traverse to the end.
        """
        new_node = SinglyLinkedListNode(value)

        # If the list is empty, make the new node the head.
        if not self.head:
            self.head = new_node
            return

        # Traverse the list to find the last node.
        current_node = self.head
        while current_node.next:
            current_node = current_node.next

        # Link the new node to the end.
        current_node.next = new_node

    def search(self, value):
        """
        Searches for a node with the given value.
        Returns True if the value is found, otherwise False.
        """
        current_node = self.head
        while current_node:
            if current_node.value == value:
                return True
            current_node = current_node.next
        return False

    def __str__(self):
        """Returns a human-readable string representation of the list."""
        nodes = []
        current_node = self.head
        while current_node:
            nodes.append(str(current_node.value))
            current_node = current_node.next
        return " -> ".join(nodes)


if __name__ == "__main__":
    # --- Example Usage ---
    ll = SinglyLinkedList()

    print("Inserting nodes...")
    ll.insert("1")
    ll.insert("2")
    ll.insert("3")
    ll.insert("4")
    ll.insert("5")

    print("List:", ll)

    print("\nSearching for '3':")
    print("Found:", ll.search("3"))

    print("\nSearching for '10':")
    print("Found:", ll.search("10"))
