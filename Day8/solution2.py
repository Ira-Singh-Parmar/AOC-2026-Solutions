
seed = "snfmqphd"
password_start = 1679 + 100000000000000
password_length = 16

def get_char(index):
    # Zero-based index
    while index >= len(seed):
        # Find the extension step containing this index
        lo, hi = 1, 20_000_000

        while lo < hi:
            mid = (lo + hi) // 2
            total = len(seed) + mid * (mid + 1) // 2

            if total > index:
                hi = mid
            else:
                lo = mid + 1

        n = lo
        previous_length = len(seed) + (n - 1) * n // 2

        offset = index - previous_length

        # Map appended character back to source
        index = 2 * n - 2 - offset

    return seed[index]


password = ''.join(
    get_char(i)
    for i in range(password_start - 1,
                   password_start - 1 + password_length)
)

print(password)
