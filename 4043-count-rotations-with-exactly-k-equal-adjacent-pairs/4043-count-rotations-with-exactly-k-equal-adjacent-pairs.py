class Solution:
    def countRotations(self, s: str, k: int) -> int:
        n=len(s)
        ans=0
        for i in range(n):
            t=s[i:]+s[:i]
            c=sum(t[j]==t[j+1] for j in range(n-1))
            if c==k:
                ans+=1
        return ans