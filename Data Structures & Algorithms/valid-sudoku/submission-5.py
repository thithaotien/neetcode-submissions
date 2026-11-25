class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check row
        for r in range(9):
            s = set()
            for c in range(9):
                if board[r][c] == ".":
                    continue
                if board[r][c] in s:
                    return False
                s.add(board[r][c])

        # check column
        for c in range(9):
            s = set()
            for r in range(9):
                if board[r][c] == ".":
                    continue
                if board[r][c] in s:
                    return False
                s.add(board[r][c])

        # check box
        for square in range(9):
            s = set()
            for i in range(3):
                for j in range(3):
                    r = (square // 3) * 3 + i
                    c = (square % 3) * 3 + j
                    if board[r][c] == ".":
                        continue
                    if board[r][c] in s:
                        return False
                    s.add(board[r][c])
        return True