class Solution:
    def mergeCharacters(self, s: str, k: int) -> str:
        a=[]; d={}
        for x in s:
            if x in d and len(a)-d[x]<=k:
                continue
            d[x]=len(a)
            a.append(x)
        return ''.join(a)