class Solution:
    def findMatrix(self, nums: List[int]) -> List[List[int]]:
        ans = []
        for x in nums:
            i = sum(x in row for row in ans)
            if i == len(ans):
                ans.append([])
            ans[i].append(x)
        return ans