
def solve(data):
    acc = 2026

    for line in data.strip().splitlines():
        parts = line.split()

        # Check condition, if present
        if "if" in parts:
            op = parts[7]
            value = int(parts[8])

            if op == "<" and not acc < value:
                continue
            if op == ">" and not acc > value:
                continue

        # Execute instruction
        if parts[2] == "acc":
            acc += int(parts[4])
        else:
            acc = int(parts[2]) - acc

    return acc


with open("input.txt", "r") as f:
    data = f.read()

print(solve(data))
