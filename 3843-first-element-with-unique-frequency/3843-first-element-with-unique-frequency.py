from collections import Counter

class Solution:
    def firstUniqueFreq(self, a: List[int]) -> int:
        c=Counter(a)
        f=Counter(c.values())
        return next((x for x in a if f[c[x]]==1),-1)