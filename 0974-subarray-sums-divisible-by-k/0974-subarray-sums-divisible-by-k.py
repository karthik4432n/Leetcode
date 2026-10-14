from collections import defaultdict

class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        d = defaultdict(int)
        d[0] = 1
        s = ans = 0
        for x in nums:
            s = (s+x) % k
            ans += d[s]
            d[s] += 1
        return ans