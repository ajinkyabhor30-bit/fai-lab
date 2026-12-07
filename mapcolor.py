colors = ['Red', 'Green', 'Blue']

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'C', 'D'],
    'C': ['A', 'B', 'D'],
    'D': ['B', 'C']
}

result = {}

def safe(region, color):
    for neighbour in graph[region]:
        if result.get(neighbour) == color:
            return False
    return True

def solve(region):
    if region == len(graph):
        return True

    name = list(graph.keys())[region]

    for color in colors:
        if safe(name, color):
            result[name] = color

            if solve(region + 1):
                return True

            del result[name]

    return False

if solve(0):
    print("Map Coloring:", result)
else:
    print("No solution")
