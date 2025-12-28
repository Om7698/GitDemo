from collections import deque

graph={
    'A':['B', 'C'],
    'B':['A', 'D'],
    'C':['A'],
    'D':['B']
}

def bfs(graph, start):
        visited = set()
        queue = deque([start])
        
        while queue:
            node = queue.popleft()
            if node not in visited:
                print(node, end= ' ')
                visited.add(node)
                for neighbor in graph[node]:
                        if neighbor not in visited:
                              queue.append(neighbor)

print("BFS Travel:")
bfs(graph,'A')