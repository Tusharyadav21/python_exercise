# Stack CRUD Implementation (LIFO)
# Following the structure of existing data structure implementations

class StackCRUD:
    """
    A class representing CRUD operations on a Stack (Last-In-First-Out).
    """

    def __init__(self):
        """Initializes an empty list to use as a stack."""
        self.stack = []

    def create(self, value):
        """
        Push: Adds a new value to the top of the stack.
        Time Complexity: O(1).
        """
        self.stack.append(value)
        print(f"Pushed (Create): {value}")

    def read(self):
        """
        Peek: Retrieves the value at the top of the stack without removing it.
        Returns None if stack is empty.
        Time Complexity: O(1).
        """
        if not self.stack:
            print("Read failed: Stack is empty.")
            return None
        value = self.stack[-1]
        print(f"Peeked (Read): {value}")
        return value

    def update(self, new_value):
        """
        Update: Changes the top value of the stack.
        Time Complexity: O(1).
        """
        if not self.stack:
            print("Update failed: Stack is empty.")
            return False
        old_value = self.stack[-1]
        self.stack[-1] = new_value
        print(f"Updated: Top from {old_value} to {new_value}")
        return True

    def delete(self):
        """
        Pop: Removes the top value from the stack.
        Returns the removed value, or None if stack is empty.
        Time Complexity: O(1).
        """
        if not self.stack:
            print("Delete (Pop) failed: Stack is empty.")
            return None
        removed_value = self.stack.pop()
        print(f"Popped (Delete): {removed_value}")
        return removed_value

    def list_all(self):
        """Utility to show current stack."""
        print(f"Current Stack (Bottom to Top): {self.stack}")
        return self.stack


if __name__ == "__main__":
    # --- Example Usage ---
    s = StackCRUD()

    print("--- Push Operations (Create) ---")
    s.create(10)
    s.create(20)
    s.create(30)

    print("\n--- Peek Operation (Read) ---")
    s.read()

    print("\n--- Update Top Operation ---")
    s.update(35)

    print("\n--- Pop Operations (Delete) ---")
    s.delete()
    s.delete()

    print("\n--- Final State ---")
    s.list_all()
