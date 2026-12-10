class Solution:
    def minAbsoluteDifference(self, nums):
        Num, I, mn = 0, 0, inf
        for i, num in enumerate(nums):
            if num == 0: continue
            if Num == 3 - num and i - I < mn: 
                    mn = i - I
            Num, I = num, i

        return mn if mn != inf else -1