class Solution:
    def mirrorFrequency(self, s: str) -> int:
        ans = 0
        d = Counter(s)
        for i in range(13):
            ans += abs(d[ascii_lowercase[i]] - d[ascii_lowercase[~i]])
        for i in range(5):
            ans += abs(d[digits[i]] - d[digits[~i]])
        return ans