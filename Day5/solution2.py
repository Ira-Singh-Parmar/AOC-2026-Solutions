
from collections import deque

buttons = [
    ("append", 4),
    ("multiply", 9),
    ("append", 6),
    ("divide", 2),
    ("replace", (1, 9)),
    ("multiply", 7),
    ("replace", (0, 9)),
    ("oct", None),
    ("bksp", None)
]


def press(value, button):
    op, arg = button

    if op == "append":
        result = int(str(arg) if value == 0 else str(value) + str(arg))

    elif op == "multiply":
        result = value * arg

    elif op == "divide":
        result = value // arg

    elif op == "replace":
        a, b = arg
        result = int(str(value).replace(str(a), str(b)))

    elif op == "oct":
        result = int(oct(value)[2:])

    elif op == "bksp":
        result = value // 10

    # Microwave cannot display more than 4 digits
    if result > 9999:
        return value

    return result


def solve():
    reachable = {0}
    queue = deque([0])

    while queue:
        value = queue.popleft()

        for button in buttons:
            result = press(value, button)

            if result not in reachable:
                reachable.add(result)
                queue.append(result)

    print("Distinct numbers:", len(reachable))
    print("Sum:", sum(reachable))


solve()
