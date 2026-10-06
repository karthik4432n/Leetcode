class Solution:
    def numOfStrings(self, p: List[str], w: str) -> int:
        return sum(x in w for x in p)