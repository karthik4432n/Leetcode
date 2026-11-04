class Solution:
    def balancedStringSplit(self, s: str) -> int:
        d = ans = 0
        for c in s:
            d += 1 if c == 'R' else -1
            if d == 0:
                ans += 1
        return ans