class Solution:
    def numberOfSubarrays(self, a: List[int], k: int) -> int:
        d={0:1}; s=ans=0
        for x in a:
            s+=x&1
            ans+=d.get(s-k,0)
            d[s]=d.get(s,0)+1
        return ans