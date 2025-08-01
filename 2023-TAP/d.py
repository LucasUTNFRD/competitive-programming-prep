K = int(input())  # 1 .. K levels
# Contetst, where each C_1 to C_k  indicate the number of problems assigned at level i in a contest
C = list(map(int, input().split()))
# Problems, where each P_1 to P_k indicate teh number of problems of  of difficulty i
P = list(map(int, input().split()))


def max_contests(k, c, p):
    def can(mid):
        s = []
        for i in range(k - 1, -1, -1):
            s.append(c[i] * mid)
            x = p[i]
            while s and x > 0:
                to_sub = min(x, s[-1])
                x -= to_sub
                s[-1] -= to_sub
                if s[-1] == 0:
                    s.pop()
        return not s

    l, r = 0, 10**9 + 5
    while l < r:
        mid = (l + r + 1) // 2
        if can(mid):
            l = mid
        else:
            r = mid - 1
    return l


print(max_contests(K, C, P))
