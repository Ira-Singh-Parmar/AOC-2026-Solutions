
from collections import defaultdict
from fractions import Fraction

rules = []

with open("input.txt") as f:
    for line in f:
        parts = line.strip().split()

        name = parts[0]

        if parts[2] == "at":
            x, y = map(int, parts[3].split(","))
            rules.append((name, "at", x, y))

        elif parts[2] == "between":
            rules.append((name, "between", parts[3], parts[5]))

        elif parts[2].endswith(",") or "," in parts[2]:
            dx, dy = map(int, parts[2].split(","))
            rules.append((name, "from", parts[4], dx, dy))


# Resolve coordinates iteratively
coords = {}
changed = True

while changed:
    changed = False

    for rule in rules:
        name, operation = rule[:2]

        if operation == "at":
            position = (Fraction(rule[2]), Fraction(rule[3]))

        elif operation == "from":
            parent, dx, dy = rule[2:]
            if parent not in coords:
                continue

            position = (
                coords[parent][0] + dx,
                coords[parent][1] + dy
            )

        elif operation == "between":
            a, b = rule[2:]

            if a not in coords or b not in coords:
                continue

            position = (
                (coords[a][0] + coords[b][0]) / 2,
                (coords[a][1] + coords[b][1]) / 2
            )

        if name not in coords:
            coords[name] = position
            changed = True

        elif coords[name] != position:
            raise ValueError(
                f"Conflicting coordinates for {name}: "
                f"{coords[name]} vs {position}"
            )


# Find SHOVEL
print("SHOVEL:", coords.get("SHOVEL"))

unresolved = {
    rule[0] for rule in rules
    if rule[0] not in coords
}

print("Unresolved locations:", len(unresolved))
