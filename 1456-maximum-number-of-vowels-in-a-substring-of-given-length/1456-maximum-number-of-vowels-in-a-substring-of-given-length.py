class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        v=set('aeiou')
        c=sum(x in v for x in s[:k]); ans=c
        for i in range(k,len(s)):
            c+=s[i] in v
            c-=s[i-k] in v
            ans=max(ans,c)
        return ans