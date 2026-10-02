class Solution:
    def findMaxAverage(self, a: List[int], k: int) -> float:
        s = sum(a[:k])
        ans = s
        for i in range(k, len(a)):
            s += a[i] - a[i - k]
            ans = max(ans, s)
        return ans / k
