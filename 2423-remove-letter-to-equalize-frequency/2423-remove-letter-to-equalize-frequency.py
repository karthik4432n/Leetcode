class Solution:
    def equalFrequency(self, s: str) -> bool:
        from collections import Counter
        c=Counter(s)
        for x in c:
            c[x]-=1
            v=[n for n in c.values() if n]
            if len(set(v))==1: return True
            c[x]+=1
        return False