# Problem: Implement a queue with enqueue and dequeue operations.
class Queue:
    def __init__(self):
        self.items = []
    def enqueue(self, item):
        self.items.append(item)
    def dequeue(self):
        return self.items.pop(0)

queue = Queue()
queue.enqueue(1)
queue.enqueue(2)
print(queue.dequeue())
