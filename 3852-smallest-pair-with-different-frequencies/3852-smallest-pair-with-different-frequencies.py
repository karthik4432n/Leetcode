from collections import Counter

class Solution:
    def minDistinctFreqPair(self, a: List[int]) -> List[int]:
        c=Counter(a)
        b=sorted(c)
        for i in range(len(b)):
            for j in range(i+1,len(b)):
                if c[b[i]]!=c[b[j]]:
                    return [b[i],b[j]]
        return [-1,-1]