from collections import deque

class Graph:
    def __init__(self):
        self.adj = {}

    def AddVertex(self, v):
        if v not in self.adj:
            self.adj[v] = []

    def AddEdge(self, u, v):
        if u in self.adj and v in self.adj:
            self.adj[u].append(v)
            self.adj[v].append(u)

    def RemoveEdge(self, u, v):
        if u in self.adj and v in self.adj:
            if v in self.adj[u]: self.adj[u].remove(v)
            if u in self.adj[v]: self.adj[v].remove(u)

    def RemoveVertex(self, v):
        if v in self.adj:
            for u in list(self.adj[v]):
                self.adj[u].remove(v)
            del self.adj[v]

    def BFS(self, start=None):
        if not self.adj:
            return ""
        start = start if start is not None else list(self.adj.keys())[0]
        visited = set()
        q = deque([start])
        res = []
        while q:
            v = q.popleft()
            if v not in visited:
                visited.add(v)
                res.append(str(v))
                for u in self.adj[v]:
                    if u not in visited:
                        q.append(u)
        return " -> ".join(res)

    def DFS(self, start=None):
        if not self.adj:
            return ""
        start = start if start is not None else list(self.adj.keys())[0]
        visited = set()
        res = []
        def dfs(v):
            if v not in visited:
                visited.add(v)
                res.append(str(v))
                for u in self.adj[v]:
                    dfs(u)
        dfs(start)
        return " -> ".join(res)
