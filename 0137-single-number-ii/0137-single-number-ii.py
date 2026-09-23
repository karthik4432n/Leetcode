class Solution:
    def singleNumber(self, a: List[int]) -> int:
        x=y=0
        for n in a:
            x=(x^n)&~y
            y=(y^n)&~x
        return x