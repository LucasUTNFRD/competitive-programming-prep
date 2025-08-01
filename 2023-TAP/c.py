import heapq


def get_ints():
    return list(map(int, input().split()))


N = int(input())
R = get_ints()
B = get_ints()


def min_difference(n, r, b):
    heapq.heapify(r)  # min-heap # Log(n) heapifiy in-place
    b_max = [-x for x in b]
    heapq.heapify(b_max)  # max-heap

    friends = [0] * n
    for i in range(n):
        min_r = heapq.heappop(r)
        max_b = -heapq.heappop(b_max)
        friends[i] += min_r + max_b

    return max(friends) - min(friends)


result = min_difference(N, R, B)
print(result)
