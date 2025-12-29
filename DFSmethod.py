graph={
    'A':['B', 'C'],
    'B':['A', 'D'],
    'C':['A'],
    'D':['B']
}

def dfs(graph, start, visited= None):
    if visited is None:
        visited = set()

    visited.add(start)

    print(start, end= ' ')
    for neighbor in graph[start]:
        if neighbor not in visited:
            visited.stack(neighbor)
