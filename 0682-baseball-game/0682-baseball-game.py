class Solution:
    def calPoints(self, o: List[str]) -> int:
        s=[]
        for x in o:
            if x=='C': s.pop()
            elif x=='+': s.append(s[-1]+s[-2])
            elif x=='D': s.append(2*s[-1])
            else: s.append(int(x))
        return sum(s)