class Solution:
    def isCovered(self, ranges: List[List[int]], left: int, right: int) -> bool:
        s = set()
        for a, b in ranges:
            s.update(range(a, b + 1))
        return all(x in s for x in range(left, right + 1))