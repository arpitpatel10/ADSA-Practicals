
def hamiltonian_cycle(graph):
    n = len(graph)
    path = [-1] * n
    path[0] = 0

    def is_safe(vertex, pos):
        if graph[path[pos - 1]][vertex] == 0:
            return False

        if vertex in path:
            return False

        return True

    def solve(pos):
        if pos == n:
            return graph[path[pos - 1]][path[0]] != 0

        for vertex in range(1, n):
            if is_safe(vertex, pos):
                path[pos] = vertex

                if solve(pos + 1):
                    return True

                path[pos] = -1

        return False

    if solve(1):
        print("Hamiltonian Cycle:")
        print(path + [path[0]])
    else:
        print("No Hamiltonian Cycle Exists")


graph = [
    [0, 1, 0, 1, 0],
    [1, 0, 1, 1, 1],
    [0, 1, 0, 0, 1],
    [1, 1, 0, 0, 1],
    [0, 1, 1, 1, 0]
]

print("Name: ARPIT VINODCHANDRA PATEL")
print("Roll No.26PG030204")

hamiltonian_cycle(graph)
