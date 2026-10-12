class Solution:
    def limitOccurrences(self, nums: List[int], k: int) -> List[int]:
        ans = []
        for x in nums:
            if ans.count(x) < k:
                ans.append(x)
        return ans