class Solution:
    def minOperations(self, boxes: str) -> List[int]:
        n = len(boxes)
        ans = [0] * n
        cnt = ops = 0

        for i in range(n):
            ans[i] += ops
            cnt += int(boxes[i])
            ops += cnt

        cnt = ops = 0
        for i in range(n - 1, -1, -1):
            ans[i] += ops
            cnt += int(boxes[i])
            ops += cnt

        return ans
