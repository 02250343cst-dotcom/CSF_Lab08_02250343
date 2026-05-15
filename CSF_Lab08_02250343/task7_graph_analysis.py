# Task 7: Analyze the Graph

from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B'],
    'F': ['C']
}

# Number of vertices
num_vertices = len(graph)

# Number of edges (each edge counted twice in undirected graph)
num_edges = sum(len(v) for v in graph.values()) // 2

# Degree of each vertex
print(f"Number of vertices: {num_vertices}")
print(f"Number of edges: {num_edges}")
print("Degree of each vertex:")
for vertex, neighbors in graph.items():
    print(f"  {vertex}: {len(neighbors)}")

# Check connectivity using BFS
def is_connected(graph):
    start = next(iter(graph))
    visited = set()
    queue = deque([start])
    visited.add(start)
    while queue:
        v = queue.popleft()
        for n in graph[v]:
            if n not in visited:
                visited.add(n)
                queue.append(n)
    return len(visited) == len(graph)

print("The graph is connected." if is_connected(graph) else "The graph is not connected.")
print("The graph is undirected.")