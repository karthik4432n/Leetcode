class Solution:
    def isDigitorialPermutation(self, n: int) -> bool:
        f=[1]*10
        for i in range(1,10):
            f[i]=f[i-1]*i
        s=sum(f[int(x)] for x in str(n))
        return sorted(str(s))==sorted(str(n))