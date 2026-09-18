class Solution:
    def firstMissingPositive(self, a: List[int]) -> int:
        n=len(a)
        for i in range(n):
            while 1<=a[i]<=n and a[a[i]-1]!=a[i]:
                a[a[i]-1],a[i]=a[i],a[a[i]-1]
        for i,x in enumerate(a):
            if x!=i+1: return i+1
        return n+1