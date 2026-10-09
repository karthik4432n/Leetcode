class Solution:
    def minimumK(self, a: List[int]) -> int:
        l,r=1,10**5
        while l<r:
            m=(l+r)//2
            if sum((x+m-1)//m for x in a)<=m*m:
                r=m
            else:
                l=m+1
        return l