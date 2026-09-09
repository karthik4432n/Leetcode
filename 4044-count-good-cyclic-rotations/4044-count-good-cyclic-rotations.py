class Solution:
    def countGoodRotations(self, nums: list[int]) -> int:
        n=len(nums)
        h=n//2
        s=sum(nums)
        x=sum(nums[:h])
        ans=0
        for i in range(n):
            if x>s-x:
                ans+=1
            x+=nums[(i+h)%n]-nums[i]
        return ans