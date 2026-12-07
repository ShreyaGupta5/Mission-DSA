class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        i = 0
        
        while i < n:
            if hamsters[i] == 'H':
                # 1. Greedily place a bucket to the right so it can also feed a hamster at i + 2
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    i += 3  # Skip i + 1 (the bucket) and i + 2 (already fed by this bucket)
                # 2. Otherwise, check if we can place a bucket to the left
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    i += 1
                # 3. Trapped on both sides; impossible to feed
                else:
                    return -1
            else:
                i += 1
                
        return buckets
