class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        max_area = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    curr_area = 1
                    grid[r][c] = 0
                    q = deque()
                    q.append((r,c))
                    while q:
                        row, col = q.popleft()
                        if row - 1 >=0 and grid[row -1][col] == 1:
                            grid[row -1][col] = 0
                            q.append((row-1, col))
                            curr_area += 1
                        if row + 1 < rows and grid[row +1][col] == 1:
                            grid[row +1][col] = 0
                            q.append((row+1, col))
                            curr_area += 1
                        if col - 1 >=0 and grid[row][col - 1] == 1:
                            grid[row][col-1] = 0
                            q.append((row, col-1))
                            curr_area += 1
                        if col + 1 < cols and grid[row][col+1] == 1:
                            grid[row][col +1] = 0
                            q.append((row, col+1))
                            curr_area += 1  
                    max_area = max(max_area, curr_area) 
        return max_area