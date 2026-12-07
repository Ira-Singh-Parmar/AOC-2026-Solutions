
import numpy as np
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import lsqr

# 1. Read input
rules = []

with open("input.txt") as f:
    for line in f:
        p = line.strip().split()
        name = p[0]

        if p[2] == "at":
            x, y = map(int, p[3].split(","))
            rules.append((name, "at", x, y))

        elif p[2] == "between":
            rules.append((name, "between", p[3], p[5]))

        else:
            dx, dy = map(int, p[2].split(","))
            rules.append((name, "from", p[4], dx, dy))


# 2. Collect all locations
names = set()

for r in rules:
    names.add(r[0])

    if r[1] == "from":
        names.add(r[2])

    elif r[1] == "between":
        names.update(r[2:])


names = sorted(names)
index = {name: i for i, name in enumerate(names)}

n = len(names)

# Each location has x and y variables
def xi(name):
    return 2 * index[name]

def yi(name):
    return 2 * index[name] + 1


# 3. Build sparse linear system
m = 2 * len(rules)

A = lil_matrix((m, 2 * n), dtype=float)
b = np.zeros(m)

row = 0

for r in rules:
    name, op, *args = r

    if op == "at":
        x, y = args

        A[row, xi(name)] = 1
        b[row] = x
        row += 1

        A[row, yi(name)] = 1
        b[row] = y
        row += 1

    elif op == "from":
        parent, dx, dy = args

        A[row, xi(name)] = 1
        A[row, xi(parent)] = -1
        b[row] = dx
        row += 1

        A[row, yi(name)] = 1
        A[row, yi(parent)] = -1
        b[row] = dy
        row += 1

    elif op == "between":
        a, c = args

        A[row, xi(name)] = 2
        A[row, xi(a)] = -1
        A[row, xi(c)] = -1
        row += 1

        A[row, yi(name)] = 2
        A[row, yi(a)] = -1
        A[row, yi(c)] = -1
        row += 1


A = A.tocsr()

print("Locations:", n)
print("Equations:", row)
print("Matrix shape:", A.shape)


# 4. Solve using sparse least squares
result_x = lsqr(A, b, atol=1e-12, btol=1e-12)
solution = result_x[0]

# 5. Display X
x = solution[xi("X")]
y = solution[yi("X")]

print("\nApproximate X coordinates:")
print("X:", x)
print("Y:", y)

print("\nResidual:", result_x[3])
print("Iterations:", result_x[2])


# 6. Check whether X is uniquely determined

from scipy.sparse.linalg import lsqr

def check_unique(target_index):
    target = np.zeros(A.shape[1])
    target[target_index] = 1

    result = lsqr(
        A.T,
        target,
        atol=1e-12,
        btol=1e-12,
        iter_lim=10000
    )

    coefficients = result[0]
    residual = result[3]

    value = np.dot(coefficients, b)

    return value, residual


x_value, x_residual = check_unique(xi("X"))
y_value, y_residual = check_unique(yi("X"))

print("\n========== UNIQUENESS CHECK ==========")

print("X coordinate:", x_value)
print("X residual:", x_residual)

print("Y coordinate:", y_value)
print("Y residual:", y_residual)

tolerance = 1e-8

if x_residual < tolerance and y_residual < tolerance:
    print("\nX IS UNIQUELY DETERMINED!")
    print("Final coordinates:",
          (round(x_value), round(y_value)))
else:
    print("\nX IS NOT YET PROVEN TO BE UNIQUE.")
