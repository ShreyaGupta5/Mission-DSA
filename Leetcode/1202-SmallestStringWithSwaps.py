from collections import defaultdict
from typing import List


class Solution:

  def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
    n = len(s)
    parent = list(range(n))

    # Find with path compression
    def find(x: int) -> int:
      if parent[x] != x:
        parent[x] = find(parent[x])
      return parent[x]

    # 1. Union connected indices
    for a, b in pairs:
      root_a, root_b = find(a), find(b)
      if root_a != root_b:
        parent[root_a] = root_b

    # 2. Group characters by their connected component root
    groups = defaultdict(list)
    for i, char in enumerate(s):
      groups[find(i)].append(char)

    # 3. Sort characters in reverse so we can efficiently pop() the smallest
    for root in groups:
      groups[root].sort(reverse=True)

    # 4. Reconstruct the lexicographically smallest string
    res = []
    for i in range(n):
      root = find(i)
      res.append(groups[root].pop())

    return "".join(res)
