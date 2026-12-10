
from collections import deque
from functools import lru_cache
from heapq import heappush, heappop
from itertools import count
from pathlib import Path
import re


DIRECTIONS = [
    (-1, 0),  # Up
    (1, 0),   # Down
    (0, -1),  # Left
    (0, 1)    # Right
]


def solve_region(grid):
    rows = len(grid)
    cols = len(grid[0])

    robots = []
    shelters = []
    walls = set()

    for r in range(rows):
        for c in range(cols):
            p = r * cols + c

            if grid[r][c] == '@':
                robots.append(p)
            elif grid[r][c] == 'S':
                shelters.append(p)
            elif grid[r][c] == '#':
                walls.add(p)

    n = len(robots)
    m = len(shelters)

    if n > m:
        return -1

    start = tuple(sorted(robots))
    shelter_set = set(shelters)

    # Precompute distances from every shelter
    shelter_dist = []

    for shelter in shelters:
        dist = {shelter: 0}
        q = deque([shelter])

        while q:
            p = q.popleft()
            r, c = divmod(p, cols)

            for dr, dc in DIRECTIONS:
                nr, nc = r + dr, c + dc

                if not (0 <= nr < rows and 0 <= nc < cols):
                    continue

                np = nr * cols + nc

                if np in walls or np in dist:
                    continue

                dist[np] = dist[p] + 1
                q.append(np)

        shelter_dist.append(dist)

    # Minimum bottleneck matching heuristic
    @lru_cache(maxsize=200000)
    def heuristic(state):

        matrix = [
            [
                shelter_dist[j].get(p, float('inf'))
                for j in range(m)
            ]
            for p in state
        ]

        candidates = sorted({
            d for row in matrix for d in row
            if d != float('inf')
        })

        def can_match(limit):
            matched = [-1] * m

            def augment(i, seen):
                for j in range(m):
                    if matrix[i][j] > limit or seen[j]:
                        continue

                    seen[j] = True

                    if (matched[j] == -1 or
                            augment(matched[j], seen)):
                        matched[j] = i
                        return True

                return False

            order = sorted(
                range(n),
                key=lambda i: sum(d <= limit for d in matrix[i])
            )

            for i in order:
                if not augment(i, [False] * m):
                    return False

            return True

        left, right = 0, len(candidates) - 1

        if right < 0:
            return float('inf')

        while left < right:
            mid = (left + right) // 2

            if can_match(candidates[mid]):
                right = mid
            else:
                left = mid + 1

        if not can_match(candidates[left]):
            return float('inf')

        return candidates[left]

    # Apply a broadcast instruction
    def move(state, dr, dc):

        if dr == -1:
            ordered = sorted(state, key=lambda p: p // cols)
        elif dr == 1:
            ordered = sorted(state, key=lambda p: -(p // cols))
        elif dc == -1:
            ordered = sorted(state, key=lambda p: p % cols)
        else:
            ordered = sorted(state, key=lambda p: -(p % cols))

        result = set()

        for p in ordered:
            r, c = divmod(p, cols)
            nr, nc = r + dr, c + dc

            if 0 <= nr < rows and 0 <= nc < cols:
                np = nr * cols + nc

                if np not in walls and np not in result:
                    result.add(np)
                    continue

            result.add(p)

        return tuple(sorted(result))

    # A* search
    serial = count()
    h = heuristic(start)

    if h == float('inf'):
        return -1

    pq = [(h, 0, next(serial), start)]
    best_g = {start: 0}

    expanded = 0

    while pq:
        f, g, _, state = heappop(pq)

        if g != best_g.get(state):
            continue

        if all(p in shelter_set for p in state):
            print(f"  States expanded: {expanded:,}")
            return g

        expanded += 1

        if expanded % 100000 == 0:
            print(f"  Expanded: {expanded:,} | "
                  f"Queue: {len(pq):,} | "
                  f"Depth: {g}")

        for dr, dc in DIRECTIONS:
            nxt = move(state, dr, dc)

            ng = g + 1

            if ng >= best_g.get(nxt, float('inf')):
                continue

            nh = heuristic(nxt)

            if nh == float('inf'):
                continue

            best_g[nxt] = ng

            heappush(
                pq,
                (ng + nh, ng, next(serial), nxt)
            )

    return -1


def main():
    input_path = Path(__file__).with_name("input.txt")

    with open(input_path, "r") as f:
        data = f.read().strip()

    regions = [
        block.splitlines()
        for block in re.split(r'\n\s*\n', data)
        if block.strip()
    ]

    answers = []

    for i, region in enumerate(regions, 1):
        print(f"\nProcessing region {i}...")

        result = solve_region(region)
        answers.append(result)

        print(f"Region {i}: {result}")

    if all(x >= 0 for x in answers):
        from math import prod

        print("\nIndividual results:", answers)
        print("Final product:", prod(answers))
    else:
        print("\nAt least one region has no solution.")


if __name__ == "__main__":
    main()
