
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

    def dfs_util(self, vertex, visited):
        visited.add(vertex)
        print(vertex, end=" ")

        for neighbour in self.graph[vertex]:
            if neighbour not in visited:
                self.dfs_util(neighbour, visited)

    def dfs(self, start):
        if start not in self.graph:
            print("Starting vertex not found")
            return

        visited = set()

        print("DFS Traversal:", end=" ")

        self.dfs_util(start, visited)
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

g.dfs(0)
