import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # Precompute least common multiples (LCM)
        ab = math.lcm(a, b)
        bc = math.lcm(b, c)
        ac = math.lcm(a, c)
        abc = math.lcm(ab, c)

        def count_ugly(x: int) -> int:
            # Inclusion-exclusion principle to count numbers <= x divisible by a, b, or c
            return (
                (x // a) + (x // b) + (x // c)
                - (x // ab) - (x // bc) - (x // ac)
                + (x // abc)
            )

        # Problem guarantees the answer is within [1, 2 * 10^9]
        left, right = 1, 2 * 10**9
        
        while left < right:
            mid = (left + right) // 2
            if count_ugly(mid) >= n:
                right = mid
            else:
                left = mid + 1
                
        return left
