class Solution:
    def minimumCost(self, cost: List[int]) -> int:
        cost.sort(reverse=True)
        return sum(x for i, x in enumerate(cost) if i % 3 != 2)