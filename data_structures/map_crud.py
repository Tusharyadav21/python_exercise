# Map (Dictionary) CRUD Implementation
# Following the structure of existing data structure implementations

class MapCRUD:
    """
    A class representing CRUD operations on a Python Dictionary (Map).
    """

    def __init__(self):
        """Initializes an empty dictionary."""
        self.data = {}

    def create(self, key, value):
        """
        Create: Adds a new key-value pair.
        If key already exists, it updates it (standard dict behavior).
        """
        self.data[key] = value
        print(f"Created: {key} -> {value}")

    def read(self, key):
        """
        Read: Retrieves the value associated with a key.
        Returns None if key is not found.
        """
        value = self.data.get(key)
        print(f"Read: {key} -> {value}")
        return value

    def update(self, key, new_value):
        """
        Update: Changes the value of an existing key.
        Checks if key exists first.
        """
        if key in self.data:
            old_value = self.data[key]
            self.data[key] = new_value
            print(f"Updated: {key} from {old_value} to {new_value}")
            return True
        print(f"Update failed: Key '{key}' not found.")
        return False

    def delete(self, key):
        """
        Delete: Removes a key-value pair.
        """
        if key in self.data:
            removed_value = self.data.pop(key)
            print(f"Deleted: Key '{key}' (Value: {removed_value})")
            return True
        print(f"Delete failed: Key '{key}' not found.")
        return False

    def list_all(self):
        """Utility to show all entries."""
        print(f"Current Map: {self.data}")
        return self.data


if __name__ == "__main__":
    # --- Example Usage ---
    m = MapCRUD()

    print("--- Create Operations ---")
    m.create("id_1", "Alice")
    m.create("id_2", "Bob")
    m.create("id_3", "Charlie")

    print("\n--- Read Operations ---")
    m.read("id_1")
    m.read("id_99")  # Not found

    print("\n--- Update Operations ---")
    m.update("id_2", "Bobby")
    m.update("id_99", "Unknown")  # Not found

    print("\n--- Delete Operations ---")
    m.delete("id_3")
    m.delete("id_99")  # Not found

    print("\n--- Final State ---")
    m.list_all()
