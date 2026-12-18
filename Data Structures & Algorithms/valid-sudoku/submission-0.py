class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        #check columns
        #check 3x3 blocks

        #check rows and colums
        for i in range(9):
            row_seen = set()
            col_seen = set()
            for j in range(9):
                if board[i][j] != "." and board[i][j] in row_seen:
                    return False
                row_seen.add(board[i][j])
                if board[j][i] != "." and board[j][i] in col_seen:
                    return False
                col_seen.add(board[j][i])
        
        boxes = [set() for b in range(9)]

        for i in range(9): #through each one
            for j in range(9):
                b = (i//3) * 3 +(j//3)
                if board[i][j] != "." and board[i][j] in boxes[b]:
                    return False
                boxes[b].add(board[i][j])

        return True

        
        
        
            
            
                



        