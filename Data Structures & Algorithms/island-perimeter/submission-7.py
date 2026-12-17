class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:

        p = 0
        
        def dfs(i,j):
            nonlocal grid, p

            if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]) or grid[i][j] == 0:
                return 1
            elif grid[i][j] == 2:
                return 0
            else:
                grid[i][j] = 2

                up = dfs(i-1,j)
                down = dfs(i+1, j)
                left = dfs(i, j-1)
                right = dfs(i,j+1)

                p += up + down + left + right
                
                return 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                dfs(i,j)


        return p