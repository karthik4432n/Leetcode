from itertools import accumulate
class Solution:
    def circularGameLosers(self, n: int, k: int) -> List[int]:
        s = set(range(1, n + 1))
        for x in accumulate(range(n)):
            p = k * x % n + 1
            if p not in s: break
            s.remove(p)
        return sorted(s)