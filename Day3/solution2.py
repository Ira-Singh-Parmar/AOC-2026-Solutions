
def count_squares(grid):
    rows = len(grid)
    cols = len(grid[0])

    # Store all tree coordinates
    trees = {
        (r, c)
        for r in range(rows)
        for c in range(cols)
        if grid[r][c] == '#'
    }

    total = 0

    # Choose one corner A
    for ar, ac in trees:

        # Choose the next corner B
        for br, bc in trees:

            # Vector AB
            dr = br - ar
            dc = bc - ac

            if dr == 0 and dc == 0:
                continue

            # Rotate AB by 90 degrees
            # Both clockwise and counterclockwise orientations
            for rr, rc in [(-dc, dr), (dc, -dr)]:

                # Calculate the remaining two corners
                cr, cc = br + rr, bc + rc
                dr2, dc2 = ar + rr, ac + rc

                if (
                    (cr, cc) in trees
                    and (dr2, dc2) in trees
                ):
                    total += 1

    # Each square is counted 8 times:
    # 4 starting corners x 2 directions
    return total // 8


def main():
    try:
        with open("input.txt", "r") as file:
            grid = [
                line.strip()
                for line in file
                if line.strip()
            ]

        if not grid:
            print("Input is empty!")
            return

        width = len(grid[0])

        if any(len(row) != width for row in grid):
            print("Invalid grid: rows have different lengths.")
            return

        if any(ch not in "#." for row in grid for ch in row):
            print("Invalid characters in input.")
            return

        answer = count_squares(grid)

        print("Part 2 answer:", answer)

    except FileNotFoundError:
        print("input.txt not found!")


if __name__ == "__main__":
    main()
