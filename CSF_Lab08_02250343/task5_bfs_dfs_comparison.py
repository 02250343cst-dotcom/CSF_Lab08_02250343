# Task 5: Compare BFS and DFS Traversal

from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B'],
    'F': ['C']
}

def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)
    order = []
    while queue:
        v = queue.popleft()
        order.append(v)
        for n in graph[v]:
            if n not in visited:
                visited.add(n)
                queue.append(n)
    return order

def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()
    visited.add(start)
    order = [start]
    for n in graph[start]:
        if n not in visited:
            order += dfs(graph, n, visited)
    return order

bfs_result = bfs(graph, 'A')
dfs_result = dfs(graph, 'A')

print(f"{'Algorithm':<16} {'Data Structure':<20} {'Traversal Order':<22} {'Suitable For'}")
print("-" * 80)
print(f"{'BFS':<16} {'Queue':<20} {' '.join(bfs_result):<22} Shortest path in unweighted graph")
print(f"{'DFS':<16} {'Stack / Recursion':<20} {' '.join(dfs_result):<22} Exploring deep paths")