from collections import Counter

class Solution:
    def firstUniqueEven(self, a: List[int]) -> int:
        c=Counter(a)
        return next((x for x in a if x%2==0 and c[x]==1),-1)