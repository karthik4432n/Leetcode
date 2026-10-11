from collections import Counter

class Solution:
    def findGoodIntegers(self, n: int) -> List[int]:
        c=Counter()
        i=1
        while 2*i**3<=n:
            j=i
            while i**3+j**3<=n:
                c[i**3+j**3]+=1
                j+=1
            i+=1
        return sorted(x for x,v in c.items() if v>=2)