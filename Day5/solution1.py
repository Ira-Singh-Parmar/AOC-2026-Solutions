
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
        return int(str(arg) if value == 0 else str(value) + str(arg))

    elif op == "multiply":
        return value * arg

    elif op == "divide":
        return value // arg

    elif op == "replace":
        a, b = arg
        return int(str(value).replace(str(a), str(b)))

    elif op == "oct":
        return int(oct(value)[2:])

    elif op == "bksp":
        return value // 10


def solve():
    reachable = {0}
    current = {0}

    for _ in range(3):
        next_values = set()

        for value in current:
            for button in buttons:
                result = press(value, button)
                next_values.add(result)

        reachable.update(next_values)
        current = next_values

    print("Distinct numbers:", len(reachable))
    print("Sum:", sum(reachable))


solve()
