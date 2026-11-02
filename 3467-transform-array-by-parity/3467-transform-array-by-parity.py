class Solution:
    def transformArray(self, nums: List[int]) -> List[int]:
        return [0] * sum(x % 2 == 0 for x in nums) + [1] * sum(x % 2 for x in nums)