class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        m = len(grid)
        n = len(grid[0])
        islands = 0

        def dfs(i,j):
            nonlocal grid, m, n, islands

            if i >= m or i < 0 or j >= n or j < 0 or grid[i][j] == '0':
                return 0
            else:
                grid[i][j] = '0'

                up = dfs(i-1, j)
                down = dfs(i+1, j)
                left = dfs(i, j-1)
                right = dfs(i, j+1)
                
                return 1

        
        for i in range(m):
            for j in range(n):
                islands += dfs(i,j)



        return islands

