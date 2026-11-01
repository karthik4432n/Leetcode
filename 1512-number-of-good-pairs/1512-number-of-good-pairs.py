class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        d = {}
        ans = 0
        for x in nums:
            ans += d.get(x, 0)
            d[x] = d.get(x, 0) + 1
        return ans