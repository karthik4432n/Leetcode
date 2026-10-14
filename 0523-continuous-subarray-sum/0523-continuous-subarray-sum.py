class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        d = {0: -1}
        s = 0
        for i, x in enumerate(nums):
            s += x
            r = s % k if k else s
            if r in d:
                if i-d[r] > 1:
                    return True
            else:
                d[r] = i
        return False