graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': ['G'], 'E': ['G'],
    'F': ['G'], 'G': []
}

h = {'A': 6, 'B': 4, 'C': 2,
     'D': 3, 'E': 2, 'F': 1, 'G': 0}

def gbfs(start, goal):
    visited = []
    queue = [start]

    while queue:
        node = min(queue, key=h.get)
        queue.remove(node)

        if node not in visited:
            visited.append(node)

            if node == goal:
                break

            queue.extend(graph[node])

    return visited

print("GBFS:", gbfs('A', 'G'))
