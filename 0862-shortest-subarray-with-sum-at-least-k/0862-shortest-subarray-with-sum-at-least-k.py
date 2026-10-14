from collections import deque

class Solution:
    def shortestSubarray(self, nums: List[int], k: int) -> int:
        p = [0]
        for x in nums:
            p.append(p[-1]+x)
        q = deque()
        ans = len(nums)+1
        for i, x in enumerate(p):
            while q and x-p[q[0]] >= k:
                ans = min(ans, i-q.popleft())
            while q and p[q[-1]] >= x:
                q.pop()
            q.append(i)
        return ans if ans <= len(nums) else -1