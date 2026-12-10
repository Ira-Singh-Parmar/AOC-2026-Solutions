from collections import deque
from functools import lru_cache
from math import prod


def solve_region(grid):
    rows, cols = len(grid), len(grid[0])

    robots = []
    shelters = []

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '@':
                robots.append((r, c))
            elif grid[r][c] == 'S':
                shelters.append((r, c))

    # BFS from each robot to find shortest paths
    distances = []

    for start in robots:
        dist = {start: 0}
        queue = deque([start])

        while queue:
            r, c = queue.popleft()

            for dr, dc in ((1, 0), (-1, 0),
                           (0, 1), (0, -1)):

                nr, nc = r + dr, c + dc
                pos = (nr, nc)

                if (0 <= nr < rows and
                    0 <= nc < cols and
                    grid[nr][nc] != '#' and
                    pos not in dist):

                    dist[pos] = dist[(r, c)] + 1
                    queue.append(pos)

        distances.append([
            dist.get(s, float('inf'))
            for s in shelters
        ])

    # Bitmask DP for minimum-cost assignment
    n = len(robots)
    m = len(shelters)

    @lru_cache(None)
    def dp(i, mask):
        if i == n:
            return 0

        best = float('inf')

        for j in range(m):
            if not (mask & (1 << j)):
                cost = distances[i][j]

                best = min(
                    best,
                    cost + dp(i + 1, mask | (1 << j))
                )

        return best

    return dp(0, 0)


def main():
    # Read input.txt from the script directory
    with open("input.txt", "r") as f:
        data = f.read().strip()

    # Split regions using blank lines
    regions = [
        block.splitlines()
        for block in data.split("\n\n")
        if block.strip()
    ]

    answers = []

    for i, region in enumerate(regions, 1):
        answer = solve_region(region)
        answers.append(answer)
        print(f"Region {i}: {answer}")

    # Multiply all regional answers
    result = prod(answers)

    print("\nIndividual results:", answers)
    print("Final product:", result)


if __name__ == "__main__":
    main()
