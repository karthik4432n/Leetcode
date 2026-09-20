class Solution:
    def maxSubArray(self, a: List[int]) -> int:
        s=ans=a[0]
        for x in a[1:]:
            s=max(x,s+x)
            ans=max(ans,s)
        return ans