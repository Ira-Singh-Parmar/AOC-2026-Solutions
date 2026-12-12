
import re


def merge(intervals):
    intervals.sort(key=lambda x: (
        float('-inf') if x[0] is None else x[0]
    ))

    result = []

    for lo, hi in intervals:
        if not result:
            result.append([lo, hi])
            continue

        prev = result[-1]

        if prev[1] is None or lo is None or lo <= prev[1] + 1:
            if prev[1] is None or hi is None:
                prev[1] = None
            else:
                prev[1] = max(prev[1], hi)
        else:
            result.append([lo, hi])

    return result


def intersect(intervals, low=None, high=None):
    result = []

    for lo, hi in intervals:
        a = low if lo is None else lo if low is None else max(lo, low)
        b = high if hi is None else hi if high is None else min(hi, high)

        if a is None or b is None or a <= b:
            result.append([a, b])

    return result


def reverse_instruction(intervals, op, value):
    result = []

    for lo, hi in intervals:
        if op == "+":
            a = None if lo is None else lo - value
            b = None if hi is None else hi - value
        else:
            a = None if hi is None else value - hi
            b = None if lo is None else value - lo

        result.append([a, b])

    return result


def solve(filename):
    instructions = []

    with open(filename, "r") as f:
        for line in f:
            m = re.fullmatch(
                r"\s*acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)"
                r"(?: if acc ([<>]) (-?\d+))?\s*",
                line
            )

            if not m:
                raise ValueError(f"Invalid instruction: {line}")

            add, sub, cond, threshold = m.groups()

            op = "+" if add is not None else "-"
            value = int(add if add is not None else sub)

            instructions.append((
                op,
                value,
                cond,
                int(threshold) if threshold else None
            ))

    # Final accumulator must equal 2026
    intervals = [[2026, 2026]]

    # Process instructions backwards
    for op, value, cond, threshold in reversed(instructions):

        if cond is None:
            intervals = reverse_instruction(
                intervals, op, value
            )
            continue

        # Branch where the condition was TRUE
        true_part = reverse_instruction(
            intervals, op, value
        )

        # Apply condition to the ORIGINAL accumulator
        if cond == "<":
            true_part = intersect(
                true_part, high=threshold - 1
            )

            false_part = intersect(
                intervals, low=threshold
            )

        else:
            true_part = intersect(
                true_part, low=threshold + 1
            )

            false_part = intersect(
                intervals, high=threshold
            )

        # Merge both possible branches
        intervals = merge(true_part + false_part)

    # Count all valid integer location IDs
    total = 0

    for lo, hi in intervals:
        if lo is None or hi is None:
            return "Infinite solutions"

        total += hi - lo + 1

    return total


if __name__ == "__main__":
    print("Part Two:", solve("input.txt"))
