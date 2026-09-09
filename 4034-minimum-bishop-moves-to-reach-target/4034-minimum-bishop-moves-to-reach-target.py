class Solution:
    def minBishopMoves(self, s: list[int], t: list[int]) -> int:
        a,b=s
        c,d=t
        if s==t:
            return 0
        if (a+b)%2!=(c+d)%2:
            return -1
        if abs(a-c)==abs(b-d):
            return 1
        return 2