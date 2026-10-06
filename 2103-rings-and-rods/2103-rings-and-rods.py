class Solution:
    def countPoints(self, s: str) -> int:
        a=[set() for _ in range(10)]
        for i in range(0,len(s),2):
            a[int(s[i+1])].add(s[i])
        return sum(len(x)==3 for x in a)