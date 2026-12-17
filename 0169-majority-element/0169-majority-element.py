class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hash = {}
        r = m = 0
        for n in nums:
            hash[n] = 1 + hash.get(n, 0)
            if hash[n] > m:
                r = n
                m = hash[n]
        return r