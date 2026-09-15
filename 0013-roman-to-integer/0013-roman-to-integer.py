class Solution:
    def romanToInt(self, s: str) -> int:
        d={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
        ans=0
        for i,x in enumerate(s):
            ans += -d[x] if i+1<len(s) and d[x]<d[s[i+1]] else d[x]
        return ans