class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        d={x:i for i,x in enumerate(s)}
        ans=[]; l=r=0
        for i,x in enumerate(s):
            r=max(r,d[x])
            if i==r:
                ans.append(r-l+1)
                l=i+1
        return ans