from collections import deque
graph={
    'X':['Y','Z'],
    'Y':['X','A','B'],
    'Z':['X'],
    'A':['Y'],
    'B':['Y']
}

def bfs(graph, start):
    visited= set()
    queue=deque([start])
    while queue:
        node=queue.popleft()
        if node not in visited:
           print(node, end=" ")
           visited.add(node)
           for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)
    return visited
print("Bfs Travel")
bfs(graph, 'X')