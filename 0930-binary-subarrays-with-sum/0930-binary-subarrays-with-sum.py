class Solution:
    def numSubarraysWithSum(self, a: List[int], g: int) -> int:
        d={0:1}; s=ans=0
        for x in a:
            s+=x
            ans+=d.get(s-g,0)
            d[s]=d.get(s,0)+1
        return ans