class Solution:
    def largestString(self, nums: list[int]) -> list[str]:
        ans=[]
        for x in nums:
            q=x>>25
            x&=(1<<25)-1
            s=['z']*q
            for k in range(24,-1,-1):
                if x>>k&1:
                    s.append(chr(97+k))
            ans.append(''.join(s))
        return ans