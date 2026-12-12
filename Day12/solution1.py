
import re
import heapq
from collections import deque

def parse_rooms(filename):
    lines = [x.strip() for x in open(filename) if x.strip()]
    rooms = {}
    i = 0

    while i < len(lines):
        name = lines[i][6]
        i += 1
        n = len(lines[i])

        recursive = lines[i:i+n]
        i += n
        mundane = lines[i:i+n]
        i += n

        rooms[name] = (recursive, mundane)

    return rooms


def doors(n):
    m = n // 2
    return [(0,m), (n-1,m), (m,0), (m,n-1)]


def mundane_dist(grid):
    n = len(grid)
    starts = doors(n)
    result = {}

    for a, (sr, sc) in enumerate(starts):
        if grid[sr][sc] != '.':
            continue

        q = deque([(sr, sc)])
        dist = {(sr, sc): 0}

        while q:
            r, c = q.popleft()

            for dr, dc in ((-1,0),(1,0),(0,-1),(0,1)):
                nr, nc = r+dr, c+dc
                if (0 <= nr < n and 0 <= nc < n
                    and grid[nr][nc] == '.'
                    and (nr,nc) not in dist):
                    dist[(nr,nc)] = dist[(r,c)] + 1
                    q.append((nr,nc))

        for b, target in enumerate(starts):
            if a != b and target in dist:
                result[a,b] = dist[target]

    return result


def recursive_dist(grid, previous):
    n = len(grid)
    outer = doors(n)
    result = {}

    for source in range(4):
        sr, sc = outer[source]
        start = (sr*n+sc)*4 + source

        best = {start: 0}
        heap = [(0, start)]

        while heap:
            cost, u = heapq.heappop(heap)

            if cost != best[u]:
                continue

            cell, d = divmod(u, 4)
            r, c = divmod(cell, n)
            room = grid[r][c]

            # Travel inside the current sub-room.
            for d2 in range(4):
                if d2 == d:
                    continue

                w = previous[room].get((d,d2))
                if w is None:
                    continue

                v = cell*4+d2
                nd = cost+w

                if nd < best.get(v, float('inf')):
                    best[v] = nd
                    heapq.heappush(heap, (nd,v))

            # Cross into the adjacent room.
            moves = [
                (-1,0,1), (1,0,0),
                (0,-1,3), (0,1,2)
            ]

            dr, dc, opposite = moves[d]
            nr, nc = r+dr, c+dc

            if 0 <= nr < n and 0 <= nc < n:
                v = (nr*n+nc)*4+opposite
                nd = cost+1

                if nd < best.get(v, float('inf')):
                    best[v] = nd
                    heapq.heappush(heap, (nd,v))

        for target in range(4):
            if source == target:
                continue

            tr, tc = outer[target]
            v = (tr*n+tc)*4+target

            if v in best:
                result[source,target] = best[v]

    return result


def solve(filename):
    rooms = parse_rooms(filename)

    # Level 0: mundane room distances.
    distances = {
        name: mundane_dist(mundane)
        for name, (recursive, mundane) in rooms.items()
    }

    # Initial recursive deployment + 8 expansions.
    for level in range(9):
        distances = {
            name: recursive_dist(recursive, distances)
            for name, (recursive, mundane) in rooms.items()
        }

        print(f"Completed recursive level {level+1}")

    return distances['T'].get((2,3), -1)


answer = solve("input.txt")
print("\nFEWEST STEPS =", answer)
