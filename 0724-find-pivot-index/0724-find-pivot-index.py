class Solution:
    def pivotIndex(self, a: List[int]) -> int:
        t=sum(a); l=0
        for i,x in enumerate(a):
            if l==t-l-x: return i
            l+=x
        return -1