# For reading a single line of space-separated integers
import heapq
from sys import stdin, stdout

input, print = stdin.readline, stdout.write


# def calculate_remaining_alfajores(alfajores_bought, office_employees):
#     remaining_per_trip = []
#     min_employees = min(office_employees)
#     for trip_alfajores in alfajores_bought:
#         current_remaining = trip_alfajores
#         for employees_in_office in office_employees:
#             if current_remaining == 0:
#                 break
#
#             if current_remaining < employees_in_office:
#                 if current_remaining < min_employees:
#                     break
#                 continue
#
#             current_remaining %= employees_in_office
#         remaining_per_trip.append(current_remaining)
#     return remaining_per_trip
#
#
# # N could be at most 10^ 5 (ELEMS IN LIST)
# # Value in list could be at most 10^9
# # 10 ^ 5 * 10 ^ 10^ 5


def solve(alfajores_bought, office_employees, n):
    max_pq_a = [(-x, i) for (i, x) in enumerate(alfajores_bought)]
    heapq.heapify(max_pq_a)  # O(N)
    for e in office_employees:  # O(M)
        while max_pq_a and (-max_pq_a[0][0]) >= e:
            a, i = heapq.heappop(max_pq_a)
            r = -a % e
            heapq.heappush(max_pq_a, (-r, i))

    ans = [0] * n
    while max_pq_a:
        r, i = heapq.heappop(max_pq_a)
        ans[i] = -r

    return ans


def main():  # Read N and M
    N, _ = list(map(int, input().split()))
    A = list(map(int, input().split()))
    E = list(map(int, input().split()))

    ans = solve(A, E, N)
    print(" ".join(map(str, ans)))
    print("\n")


main()
