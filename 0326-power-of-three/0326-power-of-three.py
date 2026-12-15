class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n <= 0:
            return False
        l = 0
        r = 33
        while l <= r:
            mid = (l + r) // 2
            if 3**mid == n:
                return True
            elif 3**mid > n:
                r = mid - 1
            else:
                l = mid + 1
        return False