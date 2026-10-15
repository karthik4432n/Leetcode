class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        n=len(nums)
        s=sum(nums)
        s1=sum(set(nums))
        d=s-s1
        m=n*(n+1)//2 -s1
        return [d,m]