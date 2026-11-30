class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        s = []
        g = {}

        for n in nums2:
            while len(s) and s[-1] < n:
                g[s.pop()] = n
            s.append(n)

        return [g.get(n, -1) for n in nums1]
