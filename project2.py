def sparse_matrix():
    n = int(input())
    matrix = []
    for i in range(n):
        matrix.append(list(map(int, input().split())))

    sparse = []
    for i in range(n):
        for j in range(n):
            if matrix[i][j] != 0:
                sparse.append((i, j, matrix[i][j]))

    print(sparse)


class Array:
    def __init__(self, size):
        self.size = size
        self.data = [None] * size
        self.length = 0

    def insert(self, obj, index):
        if self.length == self.size or index < 0 or index > self.length:
            return False
        for i in range(self.length, index, -1):
            self.data[i] = self.data[i - 1]
        self.data[index] = obj
        self.length += 1
        return True

    def delete(self, index):
        if index < 0 or index >= self.length:
            return None
        removed = self.data[index]
        for i in range(index, self.length - 1):
            self.data[i] = self.data[i + 1]
        self.data[self.length - 1] = None
        self.length -= 1
        return removed

    def find(self, obj):
        for i in range(self.length):
            if self.data[i] == obj:
                return i
        return -1

    def display(self):
        print(self.data[:self.length])


def array_menu():
    size = int(input())
    arr = Array(size)

    while True:
        ch = int(input())

        if ch == 1:
            obj = input()
            idx = int(input())
            print(arr.insert(obj, idx))

        elif ch == 2:
            idx = int(input())
            print(arr.delete(idx))

        elif ch == 3:
            obj = input()
            print(arr.find(obj))

        elif ch == 4:
            arr.display()

        elif ch == 5:
            break


while True:
    print("1-Sparse Matrix  2-Array ADT  3-Exit")
    c = int(input())

    if c == 1:
        sparse_matrix()

    elif c == 2:
        array_menu()

    elif c == 3:
        break
