# Last updated: 12/22/2026, 1:02:03 PM
class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        n = len(board)

        for r in range(n):
            row = []
            for c in range(n):
                if board[r][c] in '123456789':
                    row.append(board[r][c])
            if len(row) != len(set(row)):
                return False
        
        for c in range(n):
            col = []
            for r in range(n):
                if board[r][c] in '123456789':
                    col.append(board[r][c])
            if len(col) != len(set(col)):
                return False

        subboxes = [(0,1,2), (3,4,5), (6,7,8)]
        for sbx in subboxes:
            for sby in subboxes:
                nums = []
                for i in sbx:
                    for j in sby:
                        # print(i, j)
                        if board[i][j] in '123456789':                 
                           nums.append(board[i][j])
                if len(nums) != len(set(nums)):
                    return False

        return True 



            