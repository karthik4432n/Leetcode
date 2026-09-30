class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        from collections import Counter

        n = len(s1)
        if n > len(s2):
            return False
        a = Counter(s1)
        b = Counter(s2[:n])
        if a == b:
            return True
        for i in range(n, len(s2)):
            b[s2[i]] += 1
            b[s2[i - n]] -= 1
            if b[s2[i - n]] == 0:
                del b[s2[i - n]]
            if a == b:
                return True
        return False
