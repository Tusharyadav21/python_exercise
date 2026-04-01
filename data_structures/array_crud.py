# Array (List) CRUD Implementation
# Following the structure of existing data structure implementations

class ArrayCRUD:
    """
    A class representing CRUD operations on a Python List (Array).
    """

    def __init__(self):
        """Initializes an empty list."""
        self.data = []

    def create(self, value):
        """
        Create: Appends a new value to the list.
        Time Complexity: O(1) amortized.
        """
        self.data.append(value)
        print(f"Created: {value}")

    def read(self, index):
        """
        Read: Retrieves a value at a specified index.
        Returns None if index is out of range.
        Time Complexity: O(1).
        """
        try:
            value = self.data[index]
            print(f"Read: Index {index} -> {value}")
            return value
        except IndexError:
            print(f"Read failed: Index {index} out of range.")
            return None

    def update(self, index, new_value):
        """
        Update: Replaces a value at a specified index.
        Returns True if successful, False otherwise.
        Time Complexity: O(1).
        """
        try:
            old_value = self.data[index]
            self.data[index] = new_value
            print(f"Updated: Index {index} from {old_value} to {new_value}")
            return True
        except IndexError:
            print(f"Update failed: Index {index} out of range.")
            return False

    def delete(self, index):
        """
        Delete: Removes a value at a specified index.
        Returns True if successful, False otherwise.
        Time Complexity: O(n) as it shifts subsequent elements.
        """
        try:
            removed_value = self.data.pop(index)
            print(f"Deleted: Index {index} (Value: {removed_value})")
            return True
        except IndexError:
            print(f"Delete failed: Index {index} out of range.")
            return False

    def list_all(self):
        """Utility to show all entries."""
        print(f"Current List: {self.data}")
        return self.data


if __name__ == "__main__":
    # --- Example Usage ---
    a = ArrayCRUD()

    print("--- Create Operations ---")
    a.create("Alice")
    a.create("Bob")
    a.create("Charlie")

    print("\n--- Read Operations ---")
    a.read(1)
    a.read(10)  # Out of range

    print("\n--- Update Operations ---")
    a.update(1, "Bobby")
    a.update(10, "Unknown")  # Out of range

    print("\n--- Delete Operations ---")
    a.delete(2)
    a.delete(10)  # Out of range

    print("\n--- Final State ---")
    a.list_all()
