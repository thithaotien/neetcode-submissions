from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols  = len(grid), len(grid[0])
        number_of_island = 0
        directions = [[1,0], [-1, 0], [0,1], [0, -1]]
        def bsf(r, c):
            q = deque()
            grid[r][c] = "0"
            q.append((r, c))
            while q:
                row, col = q.popleft()
                for dr, dc in directions:
                    nr , nc = row + dr, col + dc
                    if (nr < 0 or nr >= rows or nc < 0 or nc >= cols or grid[nr][nc] == "0"):
                        continue
                    q.append((nr, nc))
                    grid[nr][nc] = "0"
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == "1":
                    bsf(row, col)
                    number_of_island += 1
        return number_of_island
