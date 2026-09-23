class Solution:
    def maxProduct(self, a: List[int]) -> int:
        hi=lo=ans=a[0]
        for x in a[1:]:
            if x<0: hi,lo=lo,hi
            hi=max(x,hi*x)
            lo=min(x,lo*x)
            ans=max(ans,hi)
        return ans