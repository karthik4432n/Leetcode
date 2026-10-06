class Solution:
    def findLonely(self, a: List[int]) -> List[int]:
        from collections import Counter
        c=Counter(a)
        return [x for x in a if c[x]==1 and c[x-1]==0 and c[x+1]==0]