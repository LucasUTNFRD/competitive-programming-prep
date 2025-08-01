#include <bits/stdc++.h>
#include <iostream>
#include <queue>
#include <utility>
#include <vector>

using namespace std;

typedef long long ll;

// def solve(alfajores_bought, office_employees, n):
//     max_pq_a = [(-x, i) for (i, x) in enumerate(alfajores_bought)]
//     heapq.heapify(max_pq_a)  # O(N)
//     for e in office_employees:  # O(M)
//         while max_pq_a and (-max_pq_a[0][0]) >= e:
//             a, i = heapq.heappop(max_pq_a)
//             r = -a % e
//             heapq.heappush(max_pq_a, (-r, i))
//
//     ans = [0] * n
//     while max_pq_a:
//         r, i = heapq.heappop(max_pq_a)
//         ans[i] = -r
//
//     return ans
//
//
// def main():  # Read N and M
//     N, _ = list(map(int, input().split()))
//     A = list(map(int, input().split()))
//     E = list(map(int, input().split()))
//
//     ans = solve(A, E, N)
//     print(" ".join(map(str, ans)))
//     print("\n")

int main() {
  ios::sync_with_stdio(0);
  cin.tie(0);

  int n, m;
  cin >> n >> m;

  vector<int> a(n);
  priority_queue<std::pair<int, int>> pq;
  for (int i = 0; i < n; i++) {
    int x;
    cin >> x;
    pq.push({x, i});
  }

  while (m--) {
    int e;
    cin >> e;
    while (pq.top().first >= e) {
      auto [a, i] = pq.top();
      pq.pop();
      pq.push({a % e, i});
    }
  }
  vector<int> ans(n);
  while (!pq.empty()) {
    ans[pq.top().second] = pq.top().first;
    pq.pop();
  }

  for (auto const &i : ans)
    cout << i << " ";
  cout << endl;
  return 0;
}
