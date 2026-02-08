class Queue:
    def __init__(self, n):
        self.n = n
        self.q = [None]*n
        self.f = 0
        self.r = -1
        self.c = 0

    def is_empty(self):
        return self.c == 0

    def is_full(self):
        return self.c == self.n

    def enqueue(self, x):
        if self.is_full():
            return False
        self.r += 1
        self.q[self.r] = x
        self.c += 1
        return True

    def dequeue(self):
        if self.is_empty():
            return None
        x = self.q[self.f]
        for i in range(self.r):
            self.q[i] = self.q[i+1]
        self.r -= 1
        self.c -= 1
        return x

    def peek(self):
        return None if self.is_empty() else self.q[self.f]

    def reverse_queue(self):
        self.q[:self.c] = self.q[:self.c][::-1]
        return self.q[:self.c]


class CircularQueue:
    def __init__(self, n):
        self.n = n
        self.q = [None]*n
        self.f = 0
        self.r = -1
        self.c = 0

    def is_empty(self):
        return self.c == 0

    def is_full(self):
        return self.c == self.n

    def enqueue(self, x):
        if self.is_full():
            return False
        self.r = (self.r+1) % self.n
        self.q[self.r] = x
        self.c += 1
        return True

    def dequeue(self):
        if self.is_empty():
            return None
        x = self.q[self.f]
        self.f = (self.f+1) % self.n
        self.c -= 1
        return x

    def peek(self):
        return None if self.is_empty() else self.q[self.f]

    def reverse_queue(self):
        temp = []
        while not self.is_empty():
            temp.append(self.dequeue())
        for x in temp:
            self.enqueue(x)
        return temp


q = Queue(5)
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
print(q.dequeue())
print(q.peek())
print(q.reverse_queue())

cq = CircularQueue(5)
cq.enqueue(1)
cq.enqueue(2)
cq.enqueue(3)
print(cq.dequeue())
print(cq.peek())
print(cq.reverse_queue())
