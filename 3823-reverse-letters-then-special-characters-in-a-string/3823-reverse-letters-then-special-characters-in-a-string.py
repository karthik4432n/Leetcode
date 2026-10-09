class Solution:
    def reverseByType(self, s: str) -> str:
        a=[c for c in s if c.isalpha()][::-1]
        b=[c for c in s if not c.isalpha()][::-1]
        i=j=0
        ans=[]
        for c in s:
            if c.isalpha():
                ans.append(a[i]); i+=1
            else:
                ans.append(b[j]); j+=1
        return ''.join(ans)