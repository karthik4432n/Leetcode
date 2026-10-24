class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        a = [0] * (n + 1)
        for x, y in trust:
            a[x] -= 1
            a[y] += 1
        for i in range(1, n + 1):
            if a[i] == n - 1:
                return i
        return -1