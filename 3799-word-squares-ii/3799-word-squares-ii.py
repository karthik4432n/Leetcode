from itertools import permutations

class Solution:
    def wordSquares(self, w: List[str]) -> List[List[str]]:
        ans=[]
        for a,b,c,d in permutations(w,4):
            if a[0]==b[0] and a[3]==c[0] and d[0]==b[3] and d[3]==c[3]:
                ans.append([a,b,c,d])
        return sorted(ans)