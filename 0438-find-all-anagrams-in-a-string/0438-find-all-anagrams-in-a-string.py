class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        from collections import Counter
        n=len(p); a=Counter(p); b=Counter(s[:n]); ans=[]
        if a==b: ans.append(0)
        for i in range(n,len(s)):
            b[s[i]]+=1
            b[s[i-n]]-=1
            if b[s[i-n]]==0: del b[s[i-n]]
            if a==b: ans.append(i-n+1)
        return ans