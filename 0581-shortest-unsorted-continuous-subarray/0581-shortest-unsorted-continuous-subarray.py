class Solution:
    def findUnsortedSubarray(self, a: List[int]) -> int:
        b=sorted(a)
        l=next((i for i in range(len(a)) if a[i]!=b[i]),len(a))
        r=next((i for i in range(len(a)-1,-1,-1) if a[i]!=b[i]),-1)
        return max(0,r-l+1)