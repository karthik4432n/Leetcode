class Solution:
    def minimumOperations(self, a: List[int]) -> int:
        return sum(min(x%3,3-x%3) for x in a)