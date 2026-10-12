class Solution:
    def maxDigitRange(self, nums: List[int]) -> int:
        ans = mx = 0
        for x in nums:
            s = str(x)
            r = int(max(s)) - int(min(s))
            if r > mx:
                mx, ans = r, x
            elif r == mx:
                ans += x
        return ans