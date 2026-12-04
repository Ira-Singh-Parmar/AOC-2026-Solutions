
def min_instructions(barcode):
    n = len(barcode)

    # Try every possible instruction length
    for k in range(1, n + 1):

        # Each position in the repeating pattern can contain one known color or None
        pattern = [None] * k

        valid = True

        for i, color in enumerate(barcode):

            # Ignore unreadable colors
            if color == '?':
                continue

            pos = i % k

            # First known color at this position
            if pattern[pos] is None:
                pattern[pos] = color

            # Conflicting colors mean this pattern is invalid
            elif pattern[pos] != color:
                valid = False
                break

        if valid:
            return k

    return n


def main():
    total = 0

    with open("input.txt", "r") as file:
        barcode = ''.join(file.read().split())  # Removes all newlines and whitespace

    answer = min_instructions(barcode)
    
    print("Total barcode length:", len(barcode))
    print("Minimum instructions required:", answer)


if __name__ == "__main__":
    main()
