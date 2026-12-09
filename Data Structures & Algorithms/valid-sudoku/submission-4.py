class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ROW = len(board)
        COL = len(board[0]) 
        sub_board = {}
        row_board = {}
        col_board = {}

        for i in range(ROW):
            for j in range(COL):
                row = i
                col = j
                s_board = (i//3, j//3)
                if row not in row_board:
                    row_board[row] = []
                if col not in col_board:
                    col_board[col] = []                
                if s_board not in sub_board:
                    sub_board[s_board] = []

                if board[i][j] != '.':
                    if board[i][j] in row_board[row]:
                        return False
                    else:
                        row_board[row].append(board[i][j])
            
                    if board[i][j] in col_board[col]:
                        return False
                    else:
                        col_board[col].append(board[i][j])

                    if board[i][j] in sub_board[s_board]:
                        return False
                    else:
                        sub_board[s_board].append(board[i][j])

        return True