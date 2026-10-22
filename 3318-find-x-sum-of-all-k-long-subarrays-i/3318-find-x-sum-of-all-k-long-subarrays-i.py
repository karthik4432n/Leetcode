from collections import Counter

class Solution:
    def findXSum(self, nums: List[int], k: int, x: int) -> List[int]:
        ans = []
        for i in range(len(nums)-k+1):
            c = Counter(nums[i:i+k])
            a = sorted(c.items(), key=lambda p: (p[1], p[0]), reverse=True)
            ans.append(sum(v*f for v, f in a[:x]))
        return ans