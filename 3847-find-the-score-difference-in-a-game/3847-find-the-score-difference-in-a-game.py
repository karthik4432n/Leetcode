class Solution:
    def scoreDifference(self, a: List[int]) -> int:
        ans=k=0
        k=1
        for i,x in enumerate(a):
            if x%2: k=-k
            if i%6==5: k=-k
            ans+=k*x
        return ans