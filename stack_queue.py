class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop() if self.items else None

    def peek(self):
        return self.items[-1] if self.items else None

    def display(self):
        print("Stack:", self.items)


class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        return self.items.pop(0) if self.items else None

    def display(self):
        print("Queue:", self.items)


if __name__ == "__main__":
    s = Stack()
    s.push(10)
    s.push(20)
    s.push(30)
    s.display()
    s.pop()
    s.display()

    q = Queue()
    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")
    q.display()
    q.dequeue()
    q.display()
