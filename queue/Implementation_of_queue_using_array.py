class Queue:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def enqueue(self, item):
        self.items.append(item)

    def size(self):
        return len(self.items)

    def front(self):
        if len(self.items) == 0:
            return "cannot peek, queue is empty"
        return self.items[0]

    def rear(self):
        if len(self.items) == 0:
            return "cannot peek, queue is empty"
        return self.items[-1]

    def dequeue(self):
        if len(self.items) == 0:
            return "dequeue from empty queue"
        x = self.items.pop(0)
        return x

queue = Queue()
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
queue.enqueue(40)
print(queue.front())
print(queue.rear())
print(queue.size())
print(queue.is_empty())
print(queue.dequeue())
print(queue.front())