# --------- DFS Function (Adjacency Matrix) ----------
def dfs(node, visited):
    visited[node] = True
    print(chr(ord('A') + node), end=" ")  # Assuming nodes are labeled A, B, C...

    for i in range(len(adj_matrix[node])):
        if adj_matrix[node][i] == 1 and not visited[i]:
            dfs(i, visited)

# --------- BFS Function (Adjacency List) ----------
def bfs(start):
    visited = set()
    queue = []

    visited.add(start)
    queue.append(start)

    while queue:
        node = queue.pop(0)
        print(node, end=" ")

        for neighbor in adj_list[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

# ----------- Sample Graph Data -----------
# Adjacency Matrix for DFS
adj_matrix = [
    [0, 1, 1, 0],  # A
    [1, 0, 0, 1],  # B
    [1, 0, 0, 1],  # C
    [0, 1, 1, 0]   # D
]
size = len(adj_matrix)

# Adjacency List for BFS
adj_list = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'D'],
    'D': ['B', 'C']
}

# ----------- Main Program -----------
print("DFS Traversal starting from A (Adjacency Matrix):")
visited_array = [False] * size
dfs(0, visited_array)  # Start from A (index 0)
print("\n")

print("BFS Traversal starting from A (Adjacency List):")
bfs('A')
print("\n")