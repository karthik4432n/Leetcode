class Solution:
    def subsets(self, a: List[int]) -> List[List[int]]:
        ans=[[]]
        for x in a:
            ans += [s+[x] for s in ans]
        return ans