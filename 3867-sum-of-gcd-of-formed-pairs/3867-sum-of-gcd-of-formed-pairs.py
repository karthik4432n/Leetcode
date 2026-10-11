from math import gcd

class Solution:
    def gcdSum(self, a: List[int]) -> int:
        b=[]; m=0
        for x in a:
            m=max(m,x)
            b.append(gcd(x,m))
        b.sort()
        return sum(gcd(b[i],b[~i]) for i in range(len(b)//2))