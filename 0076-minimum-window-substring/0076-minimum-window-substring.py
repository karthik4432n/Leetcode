from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(t) > len(s): return ""
        need = Counter(t)
        missing = len(t)
        l = start = end = 0
        for r, c in enumerate(s, 1):
            if need[c] > 0: missing -= 1
            need[c] -= 1
            if missing == 0:
                while need[s[l]] < 0:
                    need[s[l]] += 1
                    l += 1
                if end == 0 or r-l < end-start:
                    start, end = l, r
                need[s[l]] += 1
                missing += 1
                l += 1
        return s[start:end]