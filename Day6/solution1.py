
from collections import defaultdict, deque

graph = defaultdict(set)

with open("input.txt") as f:
    for line in f:
        node, neighbors = line.strip().split("-")
        node = int(node)

        for neighbor in neighbors.split(","):
            neighbor = int(neighbor)
            graph[node].add(neighbor)
            graph[neighbor].add(node)

def bfs(start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in graph[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances

# Find the node with the smallest maximum distance
best_node = None
best_distance = float("inf")

for node in graph:
    distances = bfs(node)
    max_distance = max(distances.values())

    if max_distance < best_distance:
        best_distance = max_distance
        best_node = node

print("Center light ID:", best_node)
print("Maximum distance:", best_distance)
