class Solution:
    def largestAltitude(self, a: List[int]) -> int:
        s=ans=0
        for x in a:
            s+=x
            ans=max(ans,s)
        return ans