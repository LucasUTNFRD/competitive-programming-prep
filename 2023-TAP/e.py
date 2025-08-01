A, S, L, R = list(map(int, input().split()))


def s(x_i, x_n, d):
    n = ((x_n - x_i) // d) + 1
    return n * (x_i + x_n) // 2


# An arithmetic progression is a sequence of numbers where the difference
# between any two consecutive numbers is constant
def solve():
    if A == S:
        return 1
    c = 0
    for d in range(1, (R - L) + 1):
        lc = [x for x in range(A, L - 1, -d)][::-1]
        rc = [x for x in range(A, R + 1, d)]
        r = 0
        for l in lc:
            while r < len(rc) and s(l, rc[r], d) < S:
                r += 1
            if r < len(rc) and (s(l, rc[r], d) == S and l != rc[r]):
                c += 1
    return c


print(solve())
