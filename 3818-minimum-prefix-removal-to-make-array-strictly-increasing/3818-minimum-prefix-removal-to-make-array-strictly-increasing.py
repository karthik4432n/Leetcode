class Solution:
    def minimumPrefixLength(self, a: List[int]) -> int:
        i=len(a)-1
        while i>0 and a[i-1]<a[i]:
            i-=1
        return i