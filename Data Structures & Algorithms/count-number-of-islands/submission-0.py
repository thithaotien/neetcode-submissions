from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        number_of_island = 0
        queue = deque()
        visited = []
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == "1":
                    number_of_island += 1
                    queue.append((row, col))
                    grid[row][col] = "0"
                    while queue:
                        (r, c) = queue.popleft()
                        if c - 1 >=0 and grid[r][c-1] == "1":
                            queue.append((r, c -1))
                            grid[r][c-1] = "0"
                        if c + 1 < cols and grid[r][c+1] == "1":
                            queue.append((r, c+1))
                            grid[r][c+1] = "0"
                        if r - 1 >= 0 and grid[r-1][c] == "1":
                            queue.append((r-1, c))
                            grid[r -1][c] = "0"
                        if r + 1 < rows and grid[r+1][c] == "1":
                            queue.append((r+1, c))
                            grid[r +1][c] = "0"
        
        return number_of_island
