class Solution:
    def findMaxConsecutiveOnes(self, a: List[int]) -> int:
        c = ans = 0
        for x in a:
            c = c + 1 if x else 0
            ans = max(ans, c)
        return ans
