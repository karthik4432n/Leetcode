class Solution:
    def singleNumber(self, a: List[int]) -> int:
        x=0
        for n in a:
            x^=n
        return x