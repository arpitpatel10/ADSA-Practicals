
from collections import deque

class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v):
        if u not in self.graph:
            self.graph[u] = []

        if v not in self.graph:
            self.graph[v] = []

        self.graph[u].append(v)
        self.graph[v].append(u)

    def bfs(self, start):
        if start not in self.graph:
            print("Starting vertex not found")
            return

        visited = set()
        queue = deque()

        visited.add(start)
        queue.append(start)

        print("BFS Traversal:", end=" ")

        while queue:
            vertex = queue.popleft()
            print(vertex, end=" ")

            for neighbour in self.graph[vertex]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)

        print()


# Create graph
g = Graph()

print("Name: ARPIT VINODCHANDRA PATEL")
print("Roll No.: 26PG030204")

edges = [
    (0, 1),
    (0, 2),
    (1, 3),
    (1, 4),
    (2, 5),
    (2, 6)
]

for u, v in edges:
    g.add_edge(u, v)

g.bfs(0)
