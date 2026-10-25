class Solution:
    def numberOfBeams(self, bank: List[str]) -> int:
        ans = prev = 0
        for s in bank:
            n = s.count('1')
            if n:
                ans += prev * n
                prev = n
        return ans