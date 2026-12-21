from functools import cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @cache
        def solve(idx1: int, idx2: int, gap: int) -> bool:
            if idx1 == n and idx2 == m:
                return gap == 0

            if idx1 < n and s1[idx1].isdigit():
                val = 0
                for end in range(idx1, min(n, idx1 + 3)):
                    if not s1[end].isdigit():
                        break
                    val = val * 10 + int(s1[end])
                    if solve(end + 1, idx2, gap + val):
                        return True
                return False

            if idx2 < m and s2[idx2].isdigit():
                val = 0
                for end in range(idx2, min(m, idx2 + 3)):
                    if not s2[end].isdigit():
                        break
                    val = val * 10 + int(s2[end])
                    if solve(idx1, end + 1, gap - val):
                        return True
                return False

            if gap > 0 and idx2 < m:
                return solve(idx1, idx2 + 1, gap - 1)
            if gap < 0 and idx1 < n:
                return solve(idx1 + 1, idx2, gap + 1)

            if gap == 0 and idx1 < n and idx2 < m and s1[idx1] == s2[idx2]:
                return solve(idx1 + 1, idx2 + 1, 0)

            return False

        return solve(0, 0, 0)
