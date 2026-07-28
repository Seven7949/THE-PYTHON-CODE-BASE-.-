# Problem: Implement a singly linked list with insert and display methods.
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    def insert(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node
    def display(self):
        values = []
        current = self.head
        while current:
            values.append(current.value)
            current = current.next
        return values

ll = LinkedList()
ll.insert(3)
ll.insert(2)
print(ll.display())
