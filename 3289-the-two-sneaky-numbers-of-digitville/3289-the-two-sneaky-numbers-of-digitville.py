class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        s, ans = set(), []
        for x in nums:
            if x in s:
                ans.append(x)
            else:
                s.add(x)
        return ans