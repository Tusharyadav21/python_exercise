# Singly Linked List CRUD Implementation
# Following the structure of existing data structure implementations

class SinglyLinkedListNode:
    """A node in a singly linked list."""

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class SinglyLinkedListCRUD:
    """
    A class representing CRUD operations on a Singly Linked List.
    """

    def __init__(self):
        """Initializes an empty singly linked list."""
        self.head = None

    def create(self, value):
        """
        Create (Insert): Adds a new node to the end of the list.
        Time Complexity: O(n).
        """
        new_node = SinglyLinkedListNode(value)
        if not self.head:
            self.head = new_node
            print(f"Created: {value} (as head)")
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
        print(f"Created: {value}")

    def read(self, value):
        """
        Read (Search): Finds a node by its value.
        Returns the node's value if found, else None.
        Time Complexity: O(n).
        """
        current = self.head
        while current:
            if current.value == value:
                print(f"Read: {value} found.")
                return current.value
            current = current.next
        print(f"Read failed: {value} not found.")
        return None

    def update(self, old_value, new_value):
        """
        Update: Finds the first occurrence of old_value and replaces it.
        Time Complexity: O(n).
        """
        current = self.head
        while current:
            if current.value == old_value:
                current.value = new_value
                print(f"Updated: Found {old_value}, changed to {new_value}")
                return True
            current = current.next
        print(f"Update failed: {old_value} not found.")
        return False

    def delete(self, value):
        """
        Delete: Removes the first node with the specified value.
        Time Complexity: O(n).
        """
        if not self.head:
            print("Delete failed: List is empty.")
            return False

        if self.head.value == value:
            removed_value = self.head.value
            self.head = self.head.next
            print(f"Deleted: Head node (Value: {removed_value})")
            return True

        current = self.head
        while current.next:
            if current.next.value == value:
                removed_value = current.next.value
                current.next = current.next.next
                print(f"Deleted: Node (Value: {removed_value})")
                return True
            current = current.next

        print(f"Delete failed: {value} not found.")
        return False

    def list_all(self):
        """Utility to show current list."""
        nodes = []
        current = self.head
        while current:
            nodes.append(str(current.value))
            current = current.next
        print(f"Current List: {' -> '.join(nodes) if nodes else 'Empty'}")
        return nodes


if __name__ == "__main__":
    # --- Example Usage ---
    ll = SinglyLinkedListCRUD()

    print("--- Create Operations ---")
    ll.create("A")
    ll.create("B")
    ll.create("C")

    print("\n--- Read Operation ---")
    ll.read("B")
    ll.read("Z")  # Not found

    print("\n--- Update Operation ---")
    ll.update("B", "Beta")
    ll.update("Z", "Omega")  # Not found

    print("\n--- Delete Operation ---")
    ll.delete("A")
    ll.delete("Z")  # Not found

    print("\n--- Final State ---")
    ll.list_all()
