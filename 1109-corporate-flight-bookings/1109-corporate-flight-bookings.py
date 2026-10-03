class Solution:
    def corpFlightBookings(self, b: List[List[int]], n: int) -> List[int]:
        a=[0]*(n+1)
        for l,r,x in b:
            a[l-1]+=x
            a[r]-=x
        for i in range(1,n):
            a[i]+=a[i-1]
        return a[:-1]