class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        ts = n * (n + 1) // 2
        a = sum(nums)
        return ts - a