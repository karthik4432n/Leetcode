class Solution:
    def bestTower(self, a: List[List[int]], c: List[int], r: int) -> List[int]:
        x,y=c
        ans=[-1,-1]; q=-1
        for i,j,v in a:
            if abs(i-x)+abs(j-y)<=r and (v>q or v==q and [i,j]<ans):
                ans,q=[i,j],v
        return ans