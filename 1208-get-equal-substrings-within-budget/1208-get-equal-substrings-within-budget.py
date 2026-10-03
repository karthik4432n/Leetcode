class Solution:
    def equalSubstring(self, s: str, t: str, k: int) -> int:
        l=ans=0
        for r in range(len(s)):
            k-=abs(ord(s[r])-ord(t[r]))
            while k<0:
                k+=abs(ord(s[l])-ord(t[l]))
                l+=1
            ans=max(ans,r-l+1)
        return ans