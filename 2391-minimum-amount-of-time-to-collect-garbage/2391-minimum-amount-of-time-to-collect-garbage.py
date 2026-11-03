class Solution:
    def garbageCollection(self, garbage: List[str], travel: List[int]) -> int:
        ans = sum(map(len, garbage))
        for c in "MPG":
            i = max((j for j, g in enumerate(garbage) if c in g), default=0)
            ans += sum(travel[:i])
        return ans
