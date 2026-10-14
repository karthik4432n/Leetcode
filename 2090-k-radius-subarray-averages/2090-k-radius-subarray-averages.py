class Solution:
    def getAverages(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        ans = [-1]*n
        if 2*k+1 > n:
            return ans
        s = sum(nums[:2*k+1])
        for i in range(k, n-k):
            ans[i] = s//(2*k+1)
            if i+k+1 < n:
                s += nums[i+k+1]-nums[i-k]
        return ans