class Solution:
    def minimumCost(self, nums: List[int], k: int) -> int:
        cnt = cur = 0
        cur = k

        for x in nums:
            if cur < x:
                m = (x - cur + k - 1) // k
                cnt += m
                cur += m * k
            cur -= x

        return (cnt * (cnt + 1) // 2) % (10**9 + 7)