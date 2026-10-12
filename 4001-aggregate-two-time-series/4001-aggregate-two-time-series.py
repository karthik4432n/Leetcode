class Solution:
    def aggregateTimeSeries(self, series1: List[List[int]], series2: List[List[int]]) -> List[List[int]]:
        i = j = 0
        m, n = len(series1), len(series2)
        ans = []

        while i < m and j < n:
            t, a = series1[i]
            u, b = series2[j]

            if t == u:
                ans.append([t, a + b])
                i += 1
                j += 1
            elif t < u:
                ans.append([t, a + b])
                i += 1
            else:
                ans.append([u, a + b])
                j += 1

        ans.extend(series1[i:])
        ans.extend(series2[j:])
        return ans