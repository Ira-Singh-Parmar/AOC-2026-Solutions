
from collections import deque
import sys

with open("input.txt", "r") as f:
    grid = [line.strip() for line in f if line.strip()]

cost = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

# Directions: up, right, down, left
bits = {
    '|': 0b0101,
    '-': 0b1010,
    'F': 0b0110,
    '7': 0b1100,
    'L': 0b0011,
    'J': 0b1001,
}

all_shapes = list(bits.values())

H, W = len(grid), len(grid[0])

assert all(len(row) == W for row in grid)

# Each cell contains its possible connection masks.
domains = []

for r in range(H):
    row = []
    for c in range(W):
        ch = grid[r][c]

        if ch == '#':
            row.append([0])
        elif ch == '.':
            row.append(all_shapes.copy())
        else:
            row.append([bits[ch]])

    domains.append(row)

# Neighbor directions and their opposite directions.
directions = [
    (-1, 0, 0, 2),
    (0, 1, 1, 3),
    (1, 0, 2, 0),
    (0, -1, 3, 1),
]

# Repeatedly eliminate impossible shapes.
changed = True

while changed:
    changed = False

    for r in range(H):
        for c in range(W):
            for dr, dc, d, opposite in directions:
                nr, nc = r + dr, c + dc

                if not (0 <= nr < H and 0 <= nc < W):
                    # Outside the board: no connection.
                    old = domains[r][c]
                    new = [x for x in old if not (x & (1 << d))]

                    if len(new) != len(old):
                        domains[r][c] = new
                        changed = True

                    continue

                a = domains[r][c]
                b = domains[nr][nc]

                new_a = [
                    x for x in a
                    if any(
                        bool(x & (1 << d)) ==
                        bool(y & (1 << opposite))
                        for y in b
                    )
                ]

                if len(new_a) != len(a):
                    domains[r][c] = new_a
                    changed = True

# Calculate printing time.
total = 0
unresolved = 0
deduced = 0

reverse_bits = {v: k for k, v in bits.items()}

for r in range(H):
    for c in range(W):
        original = grid[r][c]
        possible = domains[r][c]

        if original == '#':
            continue

        if original == '.':
            if len(possible) != 1:
                unresolved += 1
                continue

            ch = reverse_bits[possible[0]]
            deduced += 1
        else:
            ch = original

        position_factor = 1 + r + 1000 * c
        total += cost[ch] * position_factor

print("Grid:", H, "x", W)
print("Newly deduced traces:", deduced)
print("Unresolved damaged traces:", unresolved)
print("Total printing time:", total)
