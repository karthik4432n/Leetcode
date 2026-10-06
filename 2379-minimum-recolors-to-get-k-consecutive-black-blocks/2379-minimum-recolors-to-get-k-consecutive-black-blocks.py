class Solution:
    def minimumRecolors(self, b: str, k: int) -> int:
        x=b[:k].count('W')
        ans=x
        for i in range(k,len(b)):
            x+=b[i]=='W'
            x-=b[i-k]=='W'
            ans=min(ans,x)
        return ans