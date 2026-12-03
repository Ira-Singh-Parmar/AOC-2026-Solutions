
def count_squares(grid):
    rows = len(grid)
    cols = len(grid[0])

    # Store tree positions in each row
    trees = [
        {c for c in range(cols) if grid[r][c] == '#'}
        for r in range(rows)
    ]

    total = 0

    # Check every pair of rows
    for r1 in range(rows):
        for r2 in range(r1 + 1, rows):

            # Square side length
            side = r2 - r1

            # Check possible left corners
            for c1 in trees[r1]:
                c2 = c1 + side

                # Check all four corners
                if (
                    c2 in trees[r1]
                    and c1 in trees[r2]
                    and c2 in trees[r2]
                ):
                    total += 1

    return total


def main():
    try:
        with open("input.txt", "r") as file:
            grid = [
                line.strip()
                for line in file
                if line.strip()
            ]

        if not grid:
            print("Error: input.txt is empty.")
            return

        width = len(grid[0])

        if any(len(row) != width for row in grid):
            print("Error: Grid rows have different lengths.")
            return

        if any(ch not in "#." for row in grid for ch in row):
            print("Error: Grid contains invalid characters.")
            return

        result = count_squares(grid)

        print("Total number of squares:", result)

    except FileNotFoundError:
        print("Error: input.txt not found.")


if __name__ == "__main__":
    main()
