class Solution:
    def minSubArrayLen(self, t: int, a: List[int]) -> int:
        l=s=0
        ans=len(a)+1
        for r,x in enumerate(a):
            s+=x
            while s>=t:
                ans=min(ans,r-l+1)
                s-=a[l]
                l+=1
        return 0 if ans>len(a) else ans