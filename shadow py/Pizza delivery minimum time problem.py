import sys

# Number of locations
V = 5

# Graph represented as adjacency matrix (0 = no direct path)
graph = [
    # A  B  C  D  E
    [0, 10, 5, 0, 0],  # A
    [0, 0, 2, 1, 0],   # B
    [0, 0, 0, 9, 2],   # C
    [0, 0, 0, 0, 4],   # D
    [7, 0, 0, 6, 0]    # E
]

def dijkstra(graph, start):
    visited = [False] * V
    dist = [sys.maxsize] * V
    dist[start] = 0

    for _ in range(V):
        # Find the unvisited node with the smallest distance
        min_dist = sys.maxsize
        u = -1
        for i in range(V):
            if not visited[i] and dist[i] < min_dist:
                min_dist = dist[i]
                u = i

        visited[u] = True

        # Update distance of adjacent nodes
        for v in range(V):
            if graph[u][v] > 0 and not visited[v]:
                if dist[u] + graph[u][v] < dist[v]:
                    dist[v] = dist[u] + graph[u][v]

    # Print shortest delivery times
    locations = ['A', 'B', 'C', 'D', 'E']
    print("Minimum delivery time from pizza shop (A):")
    for i in range(V):
        print(f"A -> {locations[i]} = {dist[i]} minutes")

# Run Dijkstra from node A (index 0)
dijkstra(graph, 0)