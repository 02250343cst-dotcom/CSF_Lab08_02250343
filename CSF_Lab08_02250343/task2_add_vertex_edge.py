# Task 2: Add Vertices and Edges to the Graph

graph = {}

def add_vertex(v):
    if v not in graph:
        graph[v] = []

def add_edge(v1, v2):
    if v1 in graph and v2 in graph:
        if v2 not in graph[v1]:
            graph[v1].append(v2)
        if v1 not in graph[v2]:
            graph[v2].append(v1)

def display_graph():
    print("Graph Representation:")
    for vertex, neighbors in graph.items():
        print(f"{vertex} -> {neighbors}")

# Add vertices
for v in ['A', 'B', 'C', 'D']:
    add_vertex(v)

# Add edges
add_edge('A', 'B')
add_edge('A', 'C')
add_edge('B', 'D')

display_graph()