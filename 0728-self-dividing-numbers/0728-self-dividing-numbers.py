class Solution:
    def selfDividingNumbers(self, l: int, r: int) -> List[int]:
        ans=[]
        for x in range(l,r+1):
            n=x
            while n:
                d=n%10
                if not d or x%d: break
                n//=10
            else: ans.append(x)
        return ans