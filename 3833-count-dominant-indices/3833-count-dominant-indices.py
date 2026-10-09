class Solution:
    def dominantIndices(self, a: List[int]) -> int:
        s=a[-1]; ans=0
        for i in range(len(a)-2,-1,-1):
            ans+=a[i]*(len(a)-i-1)>s
            s+=a[i]
        return ans