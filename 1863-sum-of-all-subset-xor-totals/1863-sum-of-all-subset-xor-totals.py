class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        ans = 0
        for x in nums:
            ans |= x
        return ans * (1 << (len(nums) - 1))