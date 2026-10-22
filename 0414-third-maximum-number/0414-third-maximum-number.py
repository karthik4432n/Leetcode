class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        a = sorted(set(nums), reverse=True)
        return a[2] if len(a) >= 3 else a[0]