class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        d = {}
        l = ans = 0

        for r, x in enumerate(s):
            if x in d and d[x] >= l:
                l = d[x] + 1
            d[x] = r
            ans = max(ans, r-l+1)

        return ans