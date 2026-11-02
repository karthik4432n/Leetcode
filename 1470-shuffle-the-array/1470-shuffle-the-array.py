class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        return [v for p in zip(nums[:n], nums[n:]) for v in p]