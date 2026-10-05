class Solution:
    def maximumWealth(self, a: List[List[int]]) -> int:
        return max(map(sum,a))