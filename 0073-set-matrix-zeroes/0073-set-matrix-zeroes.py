class Solution:
    def setZeroes(self, a: List[List[int]]) -> None:
        m,n=len(a),len(a[0])
        r=any(a[0][j]==0 for j in range(n))
        c=any(a[i][0]==0 for i in range(m))

        for i in range(1,m):
            for j in range(1,n):
                if a[i][j]==0:
                    a[i][0]=a[0][j]=0

        for i in range(1,m):
            for j in range(1,n):
                if a[i][0]==0 or a[0][j]==0:
                    a[i][j]=0

        if r:
            a[0]=[0]*n
        if c:
            for i in range(m):
                a[i][0]=0