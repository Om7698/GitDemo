graph={
    '30':['10', '3'],
    '10':['30', '5', '2'],
    '3':['30'],
    '5':['10'],
    '2': ['10']
}
def dfs(graph, node, visited=None):
    if visited is None:
        visited=set()
    
    if node not in visited:
        print(node, end=" ")
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(graph, neighbor, visited)
    return visited
dfs(graph, '30')