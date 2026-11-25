class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check row
        for r in range(9):
            seen = set()
            for c in range(9):
                if board[r][c] in seen:
                    return False
                if board[r][c] != ".":
                    seen.add(board[r][c])
        # check column
        for c in range(9):
            seen = set()
            for r in range(9):
                if board[r][c] in seen:
                    return False
                if board[r][c] != ".":
                    seen.add(board[r][c])
        # check box
        row1, row2 = 0, 2
        while row2 < 9:
            col1, col2 = 0, 2
            while col2 < 9:
                seen = set()
                for r in range(row1, row2 + 1):
                    for c in range(col1, col2 + 1):
                        if board[r][c] in seen:
                            return False
                        if board[r][c] != ".":
                            seen.add(board[r][c])
                col1 += 3
                col2 += 3
            row1 += 3
            row2 += 3
        
        return True