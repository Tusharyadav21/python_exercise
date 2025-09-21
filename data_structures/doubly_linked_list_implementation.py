# Single-file implementation for a Doubly Linked List.


class DoublyLinkedListNode:
    """A node in a doubly linked list."""

    def __init__(self, value, next_node=None, prev_node=None):
        self.value = value
        self.next = next_node
        self.prev = prev_node

    def __str__(self):
        """Returns the string representation of the node's value."""
        return str(self.value)


class DoublyLinkedList:
    """A class representing a doubly linked list."""

    def __init__(self):
        """Initializes an empty doubly linked list."""
        self.head = None
        self.tail = None

    def insert_at_beginning(self, value):
        """
        Inserts a new node at the beginning of the list.
        Time Complexity: O(1)
        """
        new_node = DoublyLinkedListNode(value, next_node=self.head)

        # If the list has a head, update its previous pointer.
        if self.head:
            self.head.prev = new_node
        self.head = new_node

        # If the list was empty, the new node is also the tail.
        if not self.tail:
            self.tail = new_node

    def insert_at_end(self, value):
        """
        Inserts a new node at the end of the list.
        Time Complexity: O(1)
        """
        new_node = DoublyLinkedListNode(value, prev_node=self.tail)
        print("1", self.head, self.tail, value)
        # If the list has a tail, update its next pointer.
        if self.tail:
            self.tail.next = new_node
        self.tail = new_node

        # If the list was empty, the new node is also the head.
        if not self.head:
            self.head = new_node

    def __str__(self):
        """Returns a human-readable string representation of the list."""
        nodes = []
        current_node = self.head
        while current_node:
            nodes.append(str(current_node.value))
            current_node = current_node.next
        return " <-> ".join(nodes)


if __name__ == "__main__":
    # --- Example Usage ---
    dll = DoublyLinkedList()

    print("Inserting nodes at the beginning...")
    dll.insert_at_beginning(4)
    dll.insert_at_beginning(3)
    dll.insert_at_beginning(2)
    dll.insert_at_beginning(1)
    print("List:", dll)

    print("\nInserting nodes at the end...")
    dll.insert_at_end(5)
    dll.insert_at_end(4)
    dll.insert_at_end(3)
    dll.insert_at_end(2)
    dll.insert_at_end(1)
    print("List:", dll)
