# Creating a Singly Linked List Node
class singlyLinkedListNode:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

    def __str__(self):
        return str(self.value)


# Creating a Singly LinkedList
class singlyLinkedList:
    # Initializing the Linked List
    def __init__(self, head=None):
        self.head = head

    # Inserting into the Linked List
    def insert(self, value):
        node = singlyLinkedListNode(value)

        if self.head == None:
            self.head = node
            return

        currentNode = self.head
        while True:
            if currentNode.next is None:
                currentNode.next = node
                break

            currentNode = currentNode.next

    def display(self):
        currentNode = self.head
        arr = []
        while currentNode is not None:
            arr.append(currentNode.value)
            currentNode = currentNode.next

        print(" -> ".join(arr) + " -> None")

    def search(self, value):
        curr = self.head
        while curr is not None:
            if value == curr.value:
                print(True)
                return
            curr = curr.next

        print(False)


# ll = singlyLinkedList()
# ll.insert("1")
# ll.display()
# ll.insert("2")
# ll.insert("3")
# ll.insert("4")
# ll.insert("5")
# ll.display()
# ll.search("3")


# Creating a Doubly Linked List Node
class doublyLinkedListNode:
    def __init__(self, value, next=None, prev=None):
        self.value = value
        self.next = next
        self.prev = prev

    def __str__(self):
        return str(self.value)


head = tail = doublyLinkedListNode(1)


def display(head):
    curr = head
    ele = []
    while curr:
        ele.append(str(curr.value))
        curr = curr.next

    print(" <-> ".join(ele))


display(head)


def insert_at_begining(head, tail, value):
    new_node = doublyLinkedListNode(value, next=head)
    head.prev = new_node
    return new_node, tail


def insert_at_end(head, tail, value):
    new_node = doublyLinkedListNode(value, prev=tail)
    tail.next = new_node
    return head, new_node


head, tail = insert_at_begining(head, tail, 3)
head, tail = insert_at_begining(head, tail, 5)
head, tail = insert_at_begining(head, tail, 7)
head, tail = insert_at_begining(head, tail, 9)

display(head)

head, tail = insert_at_end(head, tail, 3)
head, tail = insert_at_end(head, tail, 5)
head, tail = insert_at_end(head, tail, 7)
head, tail = insert_at_end(head, tail, 9)

display(head)


print("--------------------------------")


class doublyLinkedList:
    def __init__(self, head=None, tail=None):
        self.head = head
        self.tail = tail

    def insert_at_begining(self, value):
        if self.head == None:
            self.head = doublyLinkedListNode(value)
            return

        new_node = doublyLinkedListNode(value, next=self.head)
        self.tail = self.head
        self.head = new_node

    def insert_at_end(self, value):
        curr = self.head
        while curr:
            if curr.next is None:
                new_node = doublyLinkedListNode(value, prev=curr.prev)
                curr.next = new_node
                break

            curr = curr.next

    def display(self):
        curr = self.head
        ele = []
        while curr:
            ele.append(str(curr.value))
            curr = curr.next

        print(" <-> ".join(ele))


x = doublyLinkedList()
x.insert_at_begining(12)
x.insert_at_begining(13)
x.insert_at_begining(14)
x.insert_at_begining(15)
x.display()
x.insert_at_end(1)
x.insert_at_end(2)
x.insert_at_end(3)
x.insert_at_end(5)
x.display()
