class Solution:
    def minimumSwaps(self, nums: List[int]) -> int:
        k = len(nums) - nums.count(0)
        return nums[:k].count(0)