class Solution:
    def maxPower(self, s: str) -> int:
        ans=c=1
        for i in range(1,len(s)):
            c=c+1 if s[i]==s[i-1] else 1
            ans=max(ans,c)
        return ans