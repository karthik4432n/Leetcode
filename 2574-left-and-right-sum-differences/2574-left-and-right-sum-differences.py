class Solution:
    def leftRightDifference(self, a: List[int]) -> List[int]:
        t=sum(a); l=0
        ans=[]
        for x in a:
            t-=x
            ans.append(abs(l-t))
            l+=x
        return ans