class Solution:
    def maxIncreaseKeepingSkyline(self, grid: List[List[int]]) -> int:
        r = list(map(max, grid))
        c = list(map(max, zip(*grid)))
        return sum(min(r[i], c[j]) - grid[i][j]
                   for i in range(len(grid))
                   for j in range(len(grid[0])))