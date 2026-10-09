class Solution:
    def finalElement(self, a: List[int]) -> int:
        return max(a[0],a[-1])