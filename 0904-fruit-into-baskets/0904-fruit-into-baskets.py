class Solution:
    def totalFruit(self, a: List[int]) -> int:
        d={}; l=ans=0
        for r,x in enumerate(a):
            d[x]=d.get(x,0)+1
            while len(d)>2:
                d[a[l]]-=1
                if d[a[l]]==0: del d[a[l]]
                l+=1
            ans=max(ans,r-l+1)
        return ans