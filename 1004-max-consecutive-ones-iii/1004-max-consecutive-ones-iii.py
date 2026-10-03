class Solution:
    def longestOnes(self, a: List[int], k: int) -> int:
        l=ans=0
        for r,x in enumerate(a):
            k-=x==0
            while k<0:
                k+=a[l]==0
                l+=1
            ans=max(ans,r-l+1)
        return ans