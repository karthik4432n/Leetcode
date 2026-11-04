class Solution:
    def largestLocal(self, grid: List[List[int]]) -> List[List[int]]:
        n = len(grid)
        return [[max(grid[i+a][j+b] for a in range(3) for b in range(3))
                 for j in range(n-2)] for i in range(n-2)]