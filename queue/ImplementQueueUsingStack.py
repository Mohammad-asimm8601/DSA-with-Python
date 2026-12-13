class QueueUsingStack:
    def __init__(self):
        self.st1 = []
        self.st2 = []

    def enqueue(self, x):
        while self.st1:
            self.st2.append(self.st1.pop())
        self.st1.append(x)
        while self.st2:
            self.st1.append(self.st2.pop())

    def dequeue(self):
        if not self.st1:
            return "Stack is empty"
        return self.st1.pop()

    def peek(self):
        if not self.st1:
            return "Stack is empty"
        return self.st1[-1]

    def is_empty(self):
        return not self.st1

    def size(self):
        return len(self.st1)

queue = QueueUsingStack()
print(queue.dequeue())
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
print(queue.peek())
print(queue.dequeue())
print(queue.is_empty())
print(queue.size())

