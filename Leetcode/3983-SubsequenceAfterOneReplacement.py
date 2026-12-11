class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False

        # Earliest position after matching s's prefix
        pref = [0] * (n + 1)
        j = 0

        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1

            if j == m:
                pref[i + 1] = m + 1
            else:
                j += 1
                pref[i + 1] = j

        # Already a subsequence
        if pref[n] <= m:
            return True

        # Latest starting position for matching s's suffix
        suff = [0] * (n + 1)
        suff[n] = m
        j = m - 1

        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1

            if j < 0:
                suff[i] = -1
            else:
                suff[i] = j
                j -= 1

        # Try replacing each character of s
        for i in range(n):
            if pref[i] < suff[i + 1]:
                return True

        return False
