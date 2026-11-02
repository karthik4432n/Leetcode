from collections import Counter

class Solution:
    def maxFreqSum(self, s: str) -> int:
        c = Counter(s)
        v = max((c[x] for x in 'aeiou'), default=0)
        co = max((c[x] for x in c if x not in 'aeiou'), default=0)
        return v + co