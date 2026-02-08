class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def InsertAtBegin(self, data):
        n = Node(data)
        n.next = self.head
        self.head = n
        self.size += 1

    def InsertAtEnd(self, data):
        n = Node(data)
        if not self.head:
            self.head = n
        else:
            c = self.head
            while c.next:
                c = c.next
            c.next = n
        self.size += 1

    def InsertAtIndex(self, data, index):
        if index == 0:
            self.InsertAtBegin(data)
            return
        c = self.head
        for _ in range(index-1):
            c = c.next
        n = Node(data)
        n.next = c.next
        c.next = n
        self.size += 1

    def UpdateNode(self, data, index):
        c = self.head
        for _ in range(index):
            c = c.next
        c.data = data

    def RemoveNodeAtBegin(self):
        if not self.head:
            return None
        data = self.head.data
        self.head = self.head.next
        self.size -= 1
        return data

    def RemoveNodeAtEnd(self):
        if not self.head:
            return None
        if not self.head.next:
            data = self.head.data
            self.head = None
            self.size -= 1
            return data
        c = self.head
        while c.next.next:
            c = c.next
        data = c.next.data
        c.next = None
        self.size -= 1
        return data

    def RemoveNodeAtIndex(self, index):
        if index == 0:
            return self.RemoveNodeAtBegin()
        c = self.head
        for _ in range(index-1):
            c = c.next
        data = c.next.data
        c.next = c.next.next
        self.size -= 1
        return data

    def SizeOfList(self):
        return self.size

    def Concatenate(self, other):
        if not self.head:
            self.head = other.head
        else:
            c = self.head
            while c.next:
                c = c.next
            c.next = other.head
        self.size += other.size

    def Invert(self):
        prev = None
        c = self.head
        while c:
            nxt = c.next
            c.next = prev
            prev = c
            c = nxt
        self.head = prev
