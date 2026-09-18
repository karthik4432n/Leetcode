class Solution:
    def rotate(self, a: List[List[int]]) -> None:
        n=len(a)
        for i in range(n):
            for j in range(i+1,n):
                a[i][j],a[j][i]=a[j][i],a[i][j]
        for r in a:
            r.reverse()