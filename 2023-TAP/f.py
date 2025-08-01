from math import sqrt

N = int(input())
W, L, T_X, T_Y = list(map(int, input().split()))


def solve():
    A = [0] * N
    for i in range(N):
        x, y = map(int, input().split())
        d = (x - T_X) ** 2 + (y - T_Y) ** 2  # avoid sqrt
        A[i] = d

    R = [0] * N
    for i in range(N):
        x, y = map(int, input().split())
        d = (x - T_X) ** 2 + (y - T_Y) ** 2
        R[i] = d

    min_A = min(A)
    min_R = min(R)

    if min_A < min_R:
        winner = "A"
        points = sum(1 for d in A if d < min_R)
    else:
        winner = "R"
        points = sum(1 for d in R if d < min_A)

    return (winner, points)


print(*solve())

