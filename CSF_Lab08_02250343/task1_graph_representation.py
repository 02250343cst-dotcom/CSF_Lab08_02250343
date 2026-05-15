# Task 1: Create a Graph Using Adjacency List

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'E'],
    'D': ['B'],
    'E': ['B', 'C']
}

print("Graph Representation:")
for vertex, neighbors in graph.items():
    print(f"{vertex} -> {neighbors}")