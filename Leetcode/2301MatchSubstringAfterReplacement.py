class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:

        # Store allowed character replacements
        mp = {}

        for a, b in mappings:
            mp.setdefault(a, set()).add(b)

        # Check every possible starting position
        for i in range(len(s) - len(sub) + 1):

            match = True

            for j in range(len(sub)):

                if s[i + j] == sub[j]:
                    continue

                if s[i + j] not in mp.get(sub[j], set()):
                    match = False
                    break

            if match:
                return True

        return False
