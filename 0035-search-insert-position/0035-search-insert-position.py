class Solution:
    def searchInsert(self, a: List[int], t: int) -> int:
        l,r=0,len(a)
        while l<r:
            m=(l+r)//2
            if a[m]<t: l=m+1
            else: r=m
        return l