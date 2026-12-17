class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        n = len(grid)
        m = len(grid[0])
        res = 0

        def dfs(i,j):
            nonlocal grid, res

            if i < 0 or i >= n or j < 0 or j>=m or grid[i][j] == 0:
                return 0

            grid[i][j] = 0
            
            up = dfs(i-1, j)
            down = dfs(i+1, j)
            left = dfs(i, j-1)
            right = dfs(i, j+1)

            return 1+ up + down + left + right

        for i in range(n):

            for j in range(m):

                if grid[i][j] == 1:

                    res = max(res,dfs(i,j))
        
        return res
