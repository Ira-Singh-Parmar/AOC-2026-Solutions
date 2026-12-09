
from collections import deque
import sys

sys.setrecursionlimit(100000)

# --------------------------------------------------
# INPUT
# --------------------------------------------------

with open("input.txt", "r") as f:
    grid = [line.strip() for line in f if line.strip()]

H, W = len(grid), len(grid[0])

# Directions: up, right, down, left
directions = [
    (-1, 0, 0, 2),
    (0, 1, 1, 3),
    (1, 0, 2, 0),
    (0, -1, 3, 1),
]

# Each shape is represented by its connection directions.
shapes = {
    '|': (0, 2),
    '-': (1, 3),
    'F': (1, 2),
    '7': (2, 3),
    'L': (0, 1),
    'J': (0, 3),
}

names = list(shapes)
connections = [
    sum(1 << d for d in shapes[ch])
    for ch in names
]

shape_id = {ch: i for i, ch in enumerate(names)}

cost = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

# --------------------------------------------------
# BUILD GRAPH
# --------------------------------------------------

cells = []
cell_id = {}

for r in range(H):
    for c in range(W):
        if grid[r][c] != '#':
            i = len(cells)
            cells.append((r, c))
            cell_id[(r, c)] = i

N = len(cells)

# neighbors[i] = (neighbor_id, my_direction, their_direction)
neighbors = [[] for _ in range(N)]

for i, (r, c) in enumerate(cells):
    for dr, dc, d, opposite in directions:
        nr, nc = r + dr, c + dc

        if (nr, nc) in cell_id:
            j = cell_id[(nr, nc)]
            neighbors[i].append((j, d, opposite))

# --------------------------------------------------
# INITIAL DOMAINS
# A domain is a bitset of possible shapes.
# --------------------------------------------------

domains = []

for i, (r, c) in enumerate(cells):
    ch = grid[r][c]

    if ch == '.':
        candidates = range(6)
    else:
        candidates = [shape_id[ch]]

    domain = 0

    for s in candidates:
        mask = connections[s]
        valid = True

        # A trace cannot connect outside the board
        # or into an obstruction.
        for d, (dr, dc, _, _) in enumerate(directions):
            nr, nc = r + dr, c + dc

            if mask & (1 << d):
                if (nr, nc) not in cell_id:
                    valid = False
                    break

        if valid:
            domain |= 1 << s

    domains.append(domain)

# --------------------------------------------------
# ARC CONSISTENCY
# Adjacent tiles must agree on their connection.
# --------------------------------------------------

trail = []


def iter_shapes(domain):
    while domain:
        bit = domain & -domain
        yield bit.bit_length() - 1
        domain ^= bit


def propagate(queue):
    while queue:
        a, b, da, db = queue.popleft()

        old = domains[a]
        new = 0

        for sa in iter_shapes(old):
            va = bool(connections[sa] & (1 << da))

            supported = False

            for sb in iter_shapes(domains[b]):
                vb = bool(connections[sb] & (1 << db))

                if va == vb:
                    supported = True
                    break

            if supported:
                new |= 1 << sa

        if new == old:
            continue

        if new == 0:
            return False

        trail.append((a, old))
        domains[a] = new

        # Recheck all other neighbors of the changed cell.
        for k, direction_a, direction_k in neighbors[a]:
            if k != b:
                queue.append(
                    (k, a, direction_k, direction_a)
                )

    return True


# Initial propagation.
initial_queue = deque()

for i in range(N):
    for j, d, opposite in neighbors[i]:
        initial_queue.append((i, j, d, opposite))

if not propagate(initial_queue):
    raise RuntimeError("Initial constraints are inconsistent.")

# Initial deductions are permanent.
trail.clear()

# --------------------------------------------------
# GLOBAL CONNECTIVITY CHECK
# --------------------------------------------------

def global_check():
    possible = [[] for _ in range(N)]
    forced = [[] for _ in range(N)]

    can_connect = [[False] * 4 for _ in range(N)]
    can_disconnect = [[False] * 4 for _ in range(N)]

    for i in range(N):
        for s in iter_shapes(domains[i]):
            mask = connections[s]

            for d in range(4):
                if mask & (1 << d):
                    can_connect[i][d] = True
                else:
                    can_disconnect[i][d] = True

    for i in range(N):
        for j, d, opposite in neighbors[i]:
            if i >= j:
                continue

            one = (
                can_connect[i][d]
                and can_connect[j][opposite]
            )

            zero = (
                can_disconnect[i][d]
                and can_disconnect[j][opposite]
            )

            if not one and not zero:
                return False

            if one:
                possible[i].append(j)
                possible[j].append(i)

            if one and not zero:
                forced[i].append(j)
                forced[j].append(i)

    # Every cell needs at least two possible connections.
    # No cell can have more than two forced connections.
    for i in range(N):
        if len(possible[i]) < 2:
            return False

        if len(forced[i]) > 2:
            return False

    # All cells must still be reachable through possible edges.
    visited = {0}
    stack = [0]

    while stack:
        u = stack.pop()

        for v in possible[u]:
            if v not in visited:
                visited.add(v)
                stack.append(v)

    if len(visited) != N:
        return False

    # A forced closed loop involving only some cells
    # cannot ever be joined to the remaining cells.
    visited = set()

    for start in range(N):
        if start in visited:
            continue

        component = []
        stack = [start]
        visited.add(start)

        while stack:
            u = stack.pop()
            component.append(u)

            for v in forced[u]:
                if v not in visited:
                    visited.add(v)
                    stack.append(v)

        if (
            len(component) < N
            and all(len(forced[v]) == 2 for v in component)
        ):
            return False

    return True


# --------------------------------------------------
# BACKTRACKING
# --------------------------------------------------

nodes_searched = 0


def solve():
    global nodes_searched
    nodes_searched += 1

    if not global_check():
        return False

    # Choose the unresolved cell with the smallest domain.
    best = -1
    best_size = 7
    best_degree = -1

    for i in range(N):
        size = domains[i].bit_count()

        if size <= 1:
            continue

        degree = sum(
            domains[j].bit_count() > 1
            for j, _, _ in neighbors[i]
        )

        if (
            size < best_size
            or (size == best_size and degree > best_degree)
        ):
            best = i
            best_size = size
            best_degree = degree

    # Every cell is determined.
    if best == -1:
        return True

    # Try every possible shape.
    for s in iter_shapes(domains[best]):
        mark = len(trail)

        old = domains[best]
        trail.append((best, old))
        domains[best] = 1 << s

        queue = deque()

        for j, d, opposite in neighbors[best]:
            queue.append((j, best, opposite, d))

        if propagate(queue) and solve():
            return True

        # Undo changes made by this branch.
        while len(trail) > mark:
            i, previous = trail.pop()
            domains[i] = previous

    return False


# --------------------------------------------------
# RUN SOLVER
# --------------------------------------------------

print("Grid:", H, "x", W)
print("Trace cells:", N)
print("Starting search...")

if not solve():
    print("No solution found.")
    raise SystemExit

print("Solution found!")
print("Search nodes:", nodes_searched)

# --------------------------------------------------
# RECONSTRUCT GRID AND CALCULATE ANSWER
# --------------------------------------------------

result = [list(row) for row in grid]

total = 0

for i, (r, c) in enumerate(cells):
    s = next(iter_shapes(domains[i]))
    ch = names[s]

    result[r][c] = ch

    position_factor = 1 + r + 1000 * c
    total += cost[ch] * position_factor

# --------------------------------------------------
# VERIFY FINAL CIRCUIT
# --------------------------------------------------

visited = {0}
stack = [0]

while stack:
    u = stack.pop()

    for v, d, opposite in neighbors[u]:
        su = next(iter_shapes(domains[u]))
        sv = next(iter_shapes(domains[v]))

        if (
            connections[su] & (1 << d)
            and connections[sv] & (1 << opposite)
            and v not in visited
        ):
            visited.add(v)
            stack.append(v)

assert len(visited) == N

print("Connected circuit:", len(visited), "/", N)
print("Printing time:", total, "microseconds")
