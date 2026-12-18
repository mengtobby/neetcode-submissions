class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        m = len(grid)
        n = len(grid[0])
        INF = 2147483647
        treasure = deque()

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    treasure.append((i,j))

        directions = [(-1,0),(1,0),(0,-1),(0,1)]

        while treasure:
            i,j = treasure.popleft()

            for di, dj in directions:
                a,b = i + di, j + dj

                if 0 <= a < m and 0 <= b < n and grid[a][b] == INF:
                    grid[a][b] = grid[i][j] + 1
                    treasure.append((a,b))

                
            
        