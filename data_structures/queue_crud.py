# Queue CRUD Implementation (FIFO)
# Following the structure of existing data structure implementations
from collections import deque

class QueueCRUD:
    """
    A class representing CRUD operations on a Queue (First-In-First-Out).
    """

    def __init__(self):
        """Initializes an empty deque to use as a queue."""
        self.queue = deque()

    def create(self, value):
        """
        Enqueue: Adds a new value to the back of the queue.
        Time Complexity: O(1).
        """
        self.queue.append(value)
        print(f"Enqueued (Create): {value}")

    def read(self):
        """
        Front: Retrieves the value at the front of the queue without removing it.
        Returns None if queue is empty.
        Time Complexity: O(1).
        """
        if not self.queue:
            print("Read failed: Queue is empty.")
            return None
        value = self.queue[0]
        print(f"Read (Front): {value}")
        return value

    def update(self, new_value):
        """
        Update: Changes the value at the front of the queue.
        Time Complexity: O(1).
        """
        if not self.queue:
            print("Update failed: Queue is empty.")
            return False
        old_value = self.queue[0]
        self.queue[0] = new_value
        print(f"Updated: Front from {old_value} to {new_value}")
        return True

    def delete(self):
        """
        Dequeue: Removes the front value from the queue.
        Returns the removed value, or None if queue is empty.
        Time Complexity: O(1).
        """
        if not self.queue:
            print("Delete (Dequeue) failed: Queue is empty.")
            return None
        removed_value = self.queue.popleft()
        print(f"Dequeued (Delete): {removed_value}")
        return removed_value

    def list_all(self):
        """Utility to show current queue."""
        print(f"Current Queue (Front to Back): {list(self.queue)}")
        return list(self.queue)


if __name__ == "__main__":
    # --- Example Usage ---
    q = QueueCRUD()

    print("--- Enqueue Operations (Create) ---")
    q.create("Customer 1")
    q.create("Customer 2")
    q.create("Customer 3")

    print("\n--- Read Operation (Front) ---")
    q.read()

    print("\n--- Update Front Operation ---")
    q.update("VIP Customer 1")

    print("\n--- Dequeue Operations (Delete) ---")
    q.delete()
    q.delete()

    print("\n--- Final State ---")
    q.list_all()
