
from collections import defaultdict, deque

# 1. Build the graph
graph = defaultdict(set)

with open("input.txt") as f:
    for line in f:
        node, neighbors = line.strip().split("-")
        node = int(node)

        for neighbor in neighbors.split(","):
            neighbor = int(neighbor)
            graph[node].add(neighbor)
            graph[neighbor].add(node)


# 2. BFS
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


# 3. Calculate distances from reference lights
d1 = bfs(1)
d2 = bfs(2)
d3 = bfs(3)

# Check whether graph distances match Manhattan distances
for node in [2026, 1655, 100, 500, 1000]:
    print(f"\nLight {node}:")
    print("Distances:", d1[node], d2[node], d3[node])

# Check reference distances
print("Reference distances:")
print("1 -> 2:", d1[2], "(expected 47)")
print("1 -> 3:", d1[3], "(expected 14)")
print("2 -> 3:", d2[3], "(expected 51)")


# 4. Generate possible coordinates for every light
anchors = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35)
}

candidates = {}

for node in graph:
    possible = set()

    for x in range(100):
        for y in range(100):
            if (
                abs(x - 47) + abs(y - 30) == d1[node]
                and abs(x - 29) + abs(y - 59) == d2[node]
                and abs(x - 56) + abs(y - 35) == d3[node]
            ):
                possible.add((x, y))

    candidates[node] = possible

empty = [node for node in graph if not candidates[node]]

print("Lights with no possible coordinates:", len(empty))
print("Examples:", empty[:20])


# 5. Fix known coordinates
for node, position in anchors.items():
    candidates[node] = {position}


# 6. Constraint propagation
changed = True

while changed:
    changed = False
    updated = {}

    for node in graph:
        valid_positions = set()

        for x, y in candidates[node]:
            valid = True

            # Every connected light must be one unit away
            adjacent_positions = {
                (x + 1, y),
                (x - 1, y),
                (x, y + 1),
                (x, y - 1)
            }

            for neighbor in graph[node]:
                if not adjacent_positions.intersection(
                    candidates[neighbor]
                ):
                    valid = False
                    break

            if valid:
                valid_positions.add((x, y))

        updated[node] = valid_positions

        if valid_positions != candidates[node]:
            changed = True

    candidates = updated


# 7. Display the answer
print("\nPossible coordinates for light 2026:")

for position in sorted(candidates[2026]):
    print(position)

print("\nNumber of possibilities:", len(candidates[2026]))
