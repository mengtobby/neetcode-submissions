class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        m = len(grid)
        n = len(grid[0])
        fresh = 0
        rotted = deque()
        time = 0
        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        # tracking fruits
        for i in range(m):
            for j in range(n):

                if grid[i][j] == 1:
                    fresh += 1

                elif grid[i][j] == 2:
                    rotted.append((i,j))
        
        #rotting process
        while rotted and fresh > 0:

            for r in range(len(rotted)):

                i,j = rotted.popleft()

                for d in directions:

                    if not(i + d[0] < 0 or i + d[0] >= m or j + d[1] < 0 or j + d[1] >= n or grid[i+d[0]][j+d[1]] == 0 or grid[i+d[0]][j+d[1]] == 2):
                        rotted.append((i + d[0], j + d[1]))
                        grid[i+d[0]][j+d[1]] = 2
                        fresh -= 1

            time += 1
        
        if fresh == 0:
            return time
        
        else:
            return -1




                